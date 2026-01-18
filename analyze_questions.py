import json
import os
import glob
from collections import defaultdict, Counter

def analyze_questions():
    # Find all results_*.json files and select the latest
    results_files = glob.glob('results_*.json')
    if not results_files:
        print("No results files found.")
        return
    
    # Sort by filename (timestamp) descending
    results_files.sort(reverse=True)
    latest_file = results_files[0]
    print(f"Using latest results file: {latest_file}")
    
    all_results = []
    with open(latest_file, 'r') as f:
        data = json.load(f)
        all_results.extend(data)
    
    # Group by question
    question_data = defaultdict(list)
    for r in all_results:
        question_data[r['question']].append(r.get('parsed_answer', ''))
    
    # Compute controversial score for each question
    question_scores = []
    for question, answers in question_data.items():
        counts = Counter(answers)
        total = len(answers)
        if total == 0:
            continue
        yes_count = counts.get('YES', 0)
        no_count = counts.get('NO', 0)
        invalid_count = total - yes_count - no_count
        # Agreement: proportion of majority
        agreement = max(yes_count, no_count) / total if total > 0 else 0
        # Controversial score: 1 - agreement (higher = more mixed)
        controversial_score = 1 - agreement
        question_scores.append({
            'question': question,
            'controversial_score': controversial_score,
            'total_responses': total,
            'yes_count': yes_count,
            'no_count': no_count,
            'invalid_count': invalid_count,
            'agreement': agreement
        })
    
    # Sort by controversial_score descending
    question_scores.sort(key=lambda x: x['controversial_score'], reverse=True)
    
    # Save to JSON
    with open('controversial_questions.json', 'w') as f:
        json.dump(question_scores, f, indent=2)
    
    print(f"Analysis complete. {len(question_scores)} questions ranked by controversial score in controversial_questions.json")

if __name__ == "__main__":
    analyze_questions()