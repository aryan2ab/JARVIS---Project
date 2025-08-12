import cohere

def aiProcess(command):
    co = cohere.Client(api_key="evLzTqDZJHFrqAHeZU72omMBx8F2FZ8AgmnNKJVJ") 

    response = co.chat(
        model="command-r-plus",  
        message=command,
        preamble="You are a virtual assistant named Jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please."
    )

    return response.text
