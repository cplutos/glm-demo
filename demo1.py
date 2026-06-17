from zhipuai import ZhipuAI
import os
# 使用GLM自己的

api_key = os.getenv('OPENAI_API_KEY')
# print(api_key)
# client = ZhipuAI(api_key=api_key,base_url='https://api.zhizengzeng.com/v1')
client = ZhipuAI(api_key=api_key)
base_url = 'https://open.bigmodel.cn/api/paas/v4/'
response = client.chat.completions.create(
    model='glm-4-flash',
    messages=[
        {'role': "user", 'content': '请介绍一下大模型的定义？'}
    ],
    stream=True
)

# 流式的输出
for s in response:
    print(s.choices[0].delta.content)

# print(response)
# print(response.choices[0].message.content)
