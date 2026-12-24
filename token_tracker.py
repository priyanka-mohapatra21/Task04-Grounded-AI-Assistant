
class TokenTracker:

    def __init__(self):
        self.total_input_tokens = 0
        self.total_output_tokens = 0
        self.total_requests = 0

    def count_tokens(self, text):
        # Approximate token count without a paid API
        return len(text.split())

    def track(self, input_text, output_text):

        input_tokens = self.count_tokens(input_text)
        output_tokens = self.count_tokens(output_text)

        self.total_input_tokens += input_tokens
        self.total_output_tokens += output_tokens
        self.total_requests += 1

        return input_tokens, output_tokens

    def get_summary(self):

        return {
            "total_requests": self.total_requests,
            "input_tokens": self.total_input_tokens,
            "output_tokens": self.total_output_tokens,
            "total_tokens": (
                self.total_input_tokens +
                self.total_output_tokens
            ),
            "api_cost": 0.0
        }
