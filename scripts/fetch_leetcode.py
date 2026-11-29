#!/usr/bin/env python3
"""Snapshot public LeetCode GraphQL study-plan and question data, with resume support."""
from __future__ import annotations

import argparse
import datetime as dt
import json
import pathlib
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
ENDPOINT = 'https://leetcode.com/graphql/'
PLAN_QUERY = '''query { studyPlanV2Detail(planSlug: "top-interview-150") {
 slug name planSubGroups { slug name questions { titleSlug title questionFrontendId difficulty } }
} }'''
QUESTION_FIELDS = '''questionId questionFrontendId title titleSlug difficulty content
 exampleTestcases sampleTestCase metaData hints isPaidOnly
 codeSnippets { lang langSlug code } topicTags { name slug }'''


def query_graphql(query: str) -> dict:
    """Fetch one public API response, retrying transient HTTP/server failures."""
    request = urllib.request.Request(
        ENDPOINT, data=json.dumps({'query': query}).encode(),
        headers={'Content-Type': 'application/json', 'User-Agent': 'InterviewFieldguide/1.0 (personal study snapshot)'},
        method='POST',
    )
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                result = json.load(response)
            if result.get('errors'):
                raise ValueError(result['errors'])
            return result['data']
        except (urllib.error.URLError, TimeoutError):
            if attempt == 3:
                raise
            time.sleep(2 ** attempt)
    raise RuntimeError('No API response')


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--refresh', action='store_true', help='Refetch existing snapshots')
    parser.add_argument('--batch-size', type=int, default=5)
    args = parser.parse_args()
    if not 1 <= args.batch_size <= 10:
        parser.error('--batch-size must be between 1 and 10')
    raw = ROOT / 'data' / 'raw'
    raw.mkdir(parents=True, exist_ok=True)
    plan = query_graphql(PLAN_QUERY)['studyPlanV2Detail']
    (raw / 'study-plan.json').write_text(json.dumps(plan, ensure_ascii=False, indent=2) + '\n')
    manifest = []
    for group in plan['planSubGroups']:
        for question in group['questions']:
            manifest.append({
                'order': len(manifest) + 1, 'slug': question['titleSlug'],
                'title': question['title'], 'id': int(question['questionFrontendId']),
                'difficulty': question['difficulty'].title(), 'category': group['name'],
                'url': f"https://leetcode.com/problems/{question['titleSlug']}/",
            })
    if len(manifest) != 150 or len({p['slug'] for p in manifest}) != 150:
        raise ValueError('The upstream study plan no longer contains exactly 150 unique questions; inspect before overwriting.')
    (ROOT / 'data' / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    pending = [p for p in manifest if args.refresh or not (raw / f"{p['slug']}.json").exists()]
    for start in range(0, len(pending), args.batch_size):
        batch = pending[start:start + args.batch_size]
        query = 'query { ' + ' '.join(
            f'q{i}: question(titleSlug: {json.dumps(p["slug"])}) {{ {QUESTION_FIELDS} }}'
            for i, p in enumerate(batch)
        ) + ' }'
        data = query_graphql(query)
        for i, item in enumerate(batch):
            question = data[f'q{i}']
            if not question or not question.get('content'):
                raise ValueError(f"No public content returned for {item['slug']}")
            question['sourceUrl'] = item['url']
            question['fetchedAt'] = dt.datetime.now(dt.timezone.utc).isoformat()
            question['sourceEndpoint'] = ENDPOINT
            (raw / f"{item['slug']}.json").write_text(json.dumps(question, ensure_ascii=False, indent=2) + '\n')
        print(f"Fetched {min(start + len(batch), len(pending))}/{len(pending)} pending questions", flush=True)
        time.sleep(0.2)
    report = {
        'studyPlanUrl': 'https://leetcode.com/studyplan/top-interview-150/',
        'endpoint': ENDPOINT, 'fetchedAt': dt.datetime.now(dt.timezone.utc).isoformat(),
        'problemCount': len(manifest), 'categoryCount': len(plan['planSubGroups']),
        'source': 'LeetCode public GraphQL API',
        'testcaseScope': 'Public examples and API exampleTestcases/sampleTestCase only. Hidden judge tests are not available.',
    }
    (ROOT / 'data' / 'source.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
