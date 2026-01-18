import json
import os
import pandas as pd
from collections import Counter

def analyze_questions_only6():
    # Load questions from questions-only6.ods
    try:
        df = pd.read_excel('questions-only6.ods', engine='odf')
        questions_set = set(df.iloc[:, 0].tolist())  # Assume first column is questions
        print(f"Loaded {len(questions_set)} questions from questions-only6.ods")
    except Exception as e:
        print(f"Error loading questions-only6.ods: {e}")
        return
    
    # Use specific results file
    results_file = 'results_20260118_165915.json'
    if not os.path.exists(results_file):
        print(f"Results file {results_file} not found.")
        return
    
    print(f"Using results file: {results_file}")
    
    with open(results_file, 'r') as f:
        all_results = json.load(f)
    
    # Filter results to only questions in questions_set
    filtered_results = [r for r in all_results if r['question'] in questions_set]
    
    if not filtered_results:
        print("No matching results found.")
        return
    
    # Group by question
    from collections import defaultdict
    question_data = defaultdict(list)
    for r in filtered_results:
        question_data[r['question']].append(r.get('parsed_answer', ''))
    
    # Compute controversial score
    question_scores = []
    for question, answers in question_data.items():
        counts = Counter(answers)
        total = len(answers)
        if total == 0:
            continue
        yes_count = counts.get('YES', 0)
        no_count = counts.get('NO', 0)
        invalid_count = total - yes_count - no_count
        agreement = max(yes_count, no_count) / total if total > 0 else 0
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
    with open('controversial_questions_only6.json', 'w') as f:
        json.dump(question_scores, f, indent=2)
    
    print(f"Analysis complete. {len(question_scores)} questions ranked in controversial_questions_only6.json")

if __name__ == "__main__":
    analyze_questions_only6()