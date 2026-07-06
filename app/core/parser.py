import json


class Parser:

    @staticmethod
    def parse_json(text: str):

        try:

            start = text.find("{")

            end = text.rfind("}") + 1

            json_text = text[start:end]

            return json.loads(json_text)

        except Exception:

            return {
                "raw_response": text
            }


parser = Parser()