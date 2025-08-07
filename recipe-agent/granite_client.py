from ibm_watsonx_ai.foundation_models import Model
import os

def get_granite_response(prompt):
    model_id = "ibm/granite-13b-chat-v2"

    model_config = {
        "max_new_tokens": 256,
        "min_new_tokens": 50,
        "temperature": 0.7,
        "decoding_method": "sample"
    }

    model = Model(
        model_id=model_id,
        params=model_config,
        credentials={
            "apikey": os.getenv("IBM_API_KEY"),
            "url": "https://us-south.ml.cloud.ibm.com"
        },
        project_id=os.getenv("IBM_PROJECT_ID")
    )

    try:
        answer = model.generate_text(prompt)
    except Exception as e:
        return f"[Error] {str(e)}\n\nCheck your API key, project ID, or internet connection."

    return answer