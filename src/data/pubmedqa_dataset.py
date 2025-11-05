from typing import List
from datasets import load_dataset
from src.types.research_task import ResearchTask
import pandas as pd

def load_and_prepare_dataset() -> tuple[List[ResearchTask], List[ResearchTask]]:
    dataset = load_dataset("pubmed_qa", "pqa_l", trust_remote_code=True)
    df = dataset['train'].to_pandas()
    
    research_tasks = []
    for _, row in df.iterrows():
        context_str = " ".join(row['CONTEXTS'])
        task = ResearchTask(
            id=str(row['PUBMED_ID']),
            goal=row['QUESTION'],
            context=context_str,
            expected_decision=row['final_decision']
        )
        research_tasks.append(task)
    
    # We perform a simple 80/20 split for our training and validation sets.
    train_size = int(0.8 * len(research_tasks))
    train_set = research_tasks[:train_size]
    val_set = research_tasks[train_size:]
    
    print(f"Dataset downloaded and processed. Total samples: {len(research_tasks)}")
    print(f"Train dataset size: {len(train_set)} | Validation dataset size: {len(val_set)}")
    return train_set, val_set

# Let's execute the function.
train_dataset, val_dataset = load_and_prepare_dataset()
