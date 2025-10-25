from transformers import pipeline, AutoModelForCausalLM, AutoTokenizer

class ModelLoader:
    """
    Loads a Hugging Face text generation model and tokenizer,
    and returns a ready-to-use generation pipeline.
    """
    def __init__(self, model_name="HuggingFaceTB/SmolLM2-360M-Instruct", device=-1):
        self.model_name = model_name
        self.device = device  # -1=CPU, 0=GPU
        self.model = None
        self.tokenizer = None
        self.generator = None

    def load_model(self):
        try:
            print(f"[INFO] Loading model '{self.model_name}'...")
            self.tokenizer = AutoTokenizer.from_pretrained(self.model_name)
            self.model = AutoModelForCausalLM.from_pretrained(self.model_name)
            self.generator = pipeline(
                "text-generation",
                model=self.model,
                tokenizer=self.tokenizer,
                device=self.device
                )
            device_name = "GPU" if self.device >= 0 else "CPU"
            print(f"[INFO] Model loaded successfully on {device_name}!")
            return self.generator
        except Exception as e:
            print(f"[ERROR] Failed to load model: {e}")
            exit(1)

