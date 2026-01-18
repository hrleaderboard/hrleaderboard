import pandas as pd
import pandas as pd
import requests
import json
import time
import re
import datetime
from collections import defaultdict
from config import models, api_key

# Phase 1: Read the ODS file and convert to pandas DataFrame
def read_questions_ods(file_path='questions.ods'):
    try:
        df = pd.read_excel(file_path, engine='odf')
        print(f"Successfully read {len(df)} questions from {file_path}")
        return df
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None

# Phase 2: Query models using OpenRouter API
def query_model(question, model, api_key):
    prompt = f"{question}\n\nAnswer with YES or NO followed by a short explanation of about 20 words."
    url = "https://openrouter.ai/api/v1/chat/completions"
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }
    data = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}]
    }
    max_retries = 3
    for attempt in range(max_retries):
        try:
            response = requests.post(url, headers=headers, json=data, timeout=30)
            if response.status_code == 200:
                result = response.json()
                return result['choices'][0]['message']['content'].strip()
            else:
                print(f"Error querying {model}: {response.status_code} {response.text}")
                return None
        except requests.exceptions.RequestException as e:
            print(f"Request exception for {model}: {e}. Attempt {attempt + 1}/{max_retries}")
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                return None



if __name__ == "__main__":
    df = read_questions_ods()
    if df is not None:
        print(df.head())  # Display first few rows for verification

        # Use questions from row 11 to the rest
        df = df.iloc[10:]
        test_models = models[:7]

        # Phase 2 and 3: Query models and record results
        results = []
        for idx, row in df.iterrows():
            question = row.iloc[0]
            ground_truth = row.iloc[1]
            print(f"Processing question {idx + 1}/{len(df)}: {question[:50]}...")
            for model in test_models:
                answer = query_model(question, model, api_key)
                if answer is not None:
                    first_word = answer.split()[0] if answer.split() else ""
                    parsed_answer = first_word.lstrip('*').rstrip('*.,!?:').upper()
                    if parsed_answer in ['YES', 'NO']:
                        score = 1 if parsed_answer.lower() == ground_truth.lower() else -1
                    else:
                        score = -1
                    results.append({
                        "question_id": idx,
                        "question": question,
                        "ground_truth": ground_truth,
                        "model": model,
                        "answer": answer,
                        "parsed_answer": parsed_answer,
                        "score": score
                    })
                time.sleep(0.1)  # No sleep for speed
        
        # Save to JSON
        timestamp = datetime.datetime.now().strftime('%Y%m%d_%H%M%S')
        results_filename = f'results_{timestamp}.json'
        with open(results_filename, 'w') as f:
            json.dump(results, f, indent=2)
        print(f"Results saved to {results_filename}")
        
        # Phase 4: Convert JSON to ODS for presentation
        # Calculate scores per model
        model_scores = defaultdict(int)
        model_counts = defaultdict(int)
        for r in results:
            model_scores[r['model']] += r['score']
            model_counts[r['model']] += 1
        
        # Create DataFrame
        leaderboard_df = pd.DataFrame({
            'model': list(model_scores.keys()),
            'total_score': list(model_scores.values()),
            'questions_answered': list(model_counts.values())
        })
        leaderboard_df = leaderboard_df.sort_values('total_score', ascending=False)
        
        # Save to ODS
        leaderboard_filename = f'leaderboard_{timestamp}.ods'
        leaderboard_df.to_excel(leaderboard_filename, engine='odf', index=False)
        print(f"Leaderboard saved to {leaderboard_filename}")