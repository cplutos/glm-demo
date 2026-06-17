from openai import OpenAI
import os
# 使用OpenAI的API

api_key = os.getenv('OPENAI_API_KEY')
# print(api_key)
client = OpenAI(api_key=api_key,
                base_url='https://api.zhizengzeng.com/v1')

response = client.chat.completions.create(
    model='glm-4-0520',
    messages=[
        {'role': "user", 'content': '北京今天天气怎么样？'}
    ],
    # stream=True
)

print(response)

print(response.choices[0].message.content)