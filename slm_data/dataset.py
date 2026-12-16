import random
import os
import time
import torch
from torch.utils.data import IterableDataset, DataLoader
from datasets import load_dataset
from tokenizers import Tokenizer

class RealMixedDataset(IterableDataset):
    """
    Streams and tokenizes a fixed mixture of real datasets from Hugging Face:
    - 70% FineWeb-Edu (HuggingFaceFW/fineweb-edu)
    - 20% StarCoder-Python + Cosmopedia (HuggingFaceTB/smollm-corpus python & cosmopedia)
    - 10% Wikipedia (wikimedia/wikipedia 20231101.en)

    Tokens are packed into contiguous blocks of length `seq_len` with a fixed seed.
    """
    def __init__(self, tokenizer_name="huggyllama/llama-7b", seq_len=512, seed=1337):
        super().__init__()
        self.seq_len = seq_len
        self.seed = seed
        self.tokenizer_name = tokenizer_name
        
    def _init_tokenizer_and_streams(self):
        # Load custom tokenizer
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        tokenizer_path = os.path.join(base_dir, "slm_tokenizer", "slm_v2_tokenizer.json")
        tokenizer = Tokenizer.from_file(tokenizer_path)

        # 1. FineWeb-Edu (70%)
        fineweb_ds = load_dataset("HuggingFaceFW/fineweb-edu", name="sample-10BT", split="train", streaming=True)
        
        # 2. StarCoder-Python + Cosmopedia (20%)
        code_ds = load_dataset("HuggingFaceTB/smollm-corpus", name="cosmopedia-v2", split="train", streaming=True)
        
        # 3. Wikipedia (10%)
        wiki_ds = load_dataset("wikimedia/wikipedia", "20231101.en", split="train", streaming=True)

        return tokenizer, iter(fineweb_ds), iter(code_ds), iter(wiki_ds)

    def __iter__(self):
        tokenizer, fineweb_iter, code_iter, wiki_iter = self._init_tokenizer_and_streams()
        
        # Deterministic random generator for dataset sampling
        rng = random.Random(self.seed)
        token_buffer = []

        while True:
            prob = rng.random()
            text = ""
            try:
                if prob < 0.70:
                    text = next(fineweb_iter).get("text", "")
                elif prob < 0.90:
                    text = next(code_iter).get("text", "")
                else:
                    text = next(wiki_iter).get("text", "")
            except (StopIteration, Exception) as e:
                # Restart stream if exhausted or if transient network drop occurs
                time.sleep(1)
                try:
                    _, fineweb_iter, code_iter, wiki_iter = self._init_tokenizer_and_streams()
                except Exception:
                    time.sleep(2)
                continue

            if not text or not text.strip():
                continue

            # Tokenize text
            tokens = tokenizer.encode(text).ids
            eos_id = tokenizer.token_to_id("<|eos|>")
            if eos_id is not None:
                tokens.append(eos_id)
            
            token_buffer.extend(tokens)

            # Yield packed sequences of length seq_len + 1 (for input and target shift)
            while len(token_buffer) >= self.seq_len + 1:
                chunk = token_buffer[: self.seq_len + 1]
                token_buffer = token_buffer[self.seq_len :]

                # No need to cap token IDs to model vocab_size as custom tokenizer handles it
                
                inputs = torch.tensor(chunk[:-1], dtype=torch.long)
                targets = torch.tensor(chunk[1:], dtype=torch.long)
                yield inputs, targets

def get_real_dataloader(batch_size=8, seq_len=512, seed=1337):
    dataset = RealMixedDataset(seq_len=seq_len, seed=seed)
    return DataLoader(dataset, batch_size=batch_size, num_workers=0)
