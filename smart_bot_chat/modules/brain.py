from transformers import AutoModelForCausalLM, AutoTokenizer
import torch

class JarvisBrain:
    def __init__(self):
        self.model_name = "microsoft/DialoGPT-small"
        self.tokenizer = None
        self.model = None
        self._load_model()

    def _load_model(self):
        try:
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
        except Exception:
            pass

    def generate_response(self, user_input, history_ids=None):
        if not self.model or not self.tokenizer:
            return "Systems offline. Please check neural pathways.", None

        new_user_input_ids = self.tokenizer.encode(user_input + self.tokenizer.eos_token, return_tensors='pt')
        bot_input_ids = torch.cat([history_ids, new_user_input_ids], dim=-1) if history_ids is not None else new_user_input_ids

        chat_history_ids = self.model.generate(
            bot_input_ids, 
            max_length=1000, 
            pad_token_id=self.tokenizer.eos_token_id
        )

        response = self.tokenizer.decode(chat_history_ids[:, bot_input_ids.shape[-1]:][0], skip_special_tokens=True)
        return response, chat_history_ids
