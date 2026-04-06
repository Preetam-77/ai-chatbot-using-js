from rest_framework.decorators import api_view
from rest_framework.response import Response
from openai import OpenAI
from django.conf import settings


client = OpenAI(api_key = settings.OPEN_API_KEY)

@api_view(['POST'])
def chat_api(request):

    message =  request.data.get("message")

    Response = client.chat.completion.create(
        model= "gpt-40-mini"
        messages= [{"role": "system" , "content" : "you are a helpful assistant"}
                   {"role" : "user" , "content": message }
                   ]
    )

    return Response({
        "reply": response.choices[0].message.content
    })


