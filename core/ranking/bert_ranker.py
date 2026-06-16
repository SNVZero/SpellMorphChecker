import pymorphy3
import torch
from transformers import AutoTokenizer, AutoModelForMaskedLM
from .base_ranker import BaseRanker


class BertRanker(BaseRanker):
    def __init__(self, model_name="DeepPavlov/rubert-base-cased", device=None):
        self.device = device if device else ("cuda" if torch.cuda.is_available() else "cpu")
        self.morph = pymorphy3.MorphAnalyzer()
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForMaskedLM.from_pretrained(model_name).to(self.device).eval()

        # В core/ranking/bert_ranker.py

    def rank(self, sentence, error, candidates):
        scored_candidates = []
        parsed_orig = self.morph.parse(error.token)[0]

        for cand in candidates:
            word_str = cand.word if hasattr(cand, 'word') else str(cand)
            cand_parsed = self.morph.parse(word_str)[0]
            inflected = cand_parsed.inflect(parsed_orig.tag.grammemes)
            final_word = inflected.word if inflected else word_str

            score = self.score(sentence, error.start, error.end, final_word)
            # СОХРАНЯЕМ final_word ВМЕСТЕ С КАНДИДАТОМ
            scored_candidates.append(((cand, final_word), score))

        scored_candidates.sort(key=lambda x: x[1], reverse=True)
        return scored_candidates

    def score(self, sentence, start, end, candidate):
        try:
            # Маскирование через срезы строк (надежный метод)
            masked = sentence[:start] + self.tokenizer.mask_token + sentence[end:]
            inputs = self.tokenizer(masked, return_tensors="pt").to(self.device)

            # Находим позицию [MASK] в тензоре
            mask_token_index = (inputs.input_ids == self.tokenizer.mask_token_id).nonzero(as_tuple=True)[1]
            if len(mask_token_index) == 0: return 0.0

            with torch.no_grad():
                logits = self.model(**inputs).logits

            token_id = self.tokenizer.convert_tokens_to_ids(candidate)
            if token_id == self.tokenizer.unk_token_id: return 0.0

            probs = torch.softmax(logits[0, mask_token_index[0]], dim=-1)
            return probs[token_id].item()
        except Exception as e:
            return 0.0