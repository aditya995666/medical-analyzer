# gemini_client.py
from groq import Groq

class GeminiAPIClient:
    def __init__(self, api_key, model):
        # Groq client initialize (same variable feel)
        self.client = Groq(api_key=api_key)
        self.model_name = model
        self.vision_model = model  # Groq doesn't have separate vision, keeping for compatibility
        print(f"✅ Groq Client initialized with model: {model}")
    
    def call_for_text(self, prompt):
        """Make text-only API call to Groq"""
        try:
            print(f"📤 Sending text request... (prompt length: {len(prompt)})")
            response = self.client.chat.completions.create(
                messages=[
                    {
                        "role": "user",
                        "content": prompt,
                    }
                ],
                model=self.model_name,
            )
            result = response.choices[0].message.content
            print(f"📥 Received response: {len(result)} chars")
            print(f"📝 Response preview: {result[:200]}...")
            return result
        except Exception as e:
            print(f"❌ API Error: {str(e)}")
            raise
    
    def call_for_image(self, prompt, image):
        """Groq doesn't support vision yet, falls back to text"""
        print(f"⚠️ Groq vision not supported, using text-only mode")
        return self.call_for_text(f"{prompt}\n\n[Note: Image analysis not available in this version]")
    
    def call_for_both(self, prompt, image):
        """Groq doesn't support vision yet, falls back to text"""
        print(f"⚠️ Groq vision not supported, using text-only mode")
        return self.call_for_text(f"{prompt}\n\n[Note: Image analysis not available in this version]")