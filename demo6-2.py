import os

from langchain_classic.chains.sql_database.query import create_sql_query_chain
from langchain_community.tools import QuerySQLDatabaseTool
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI

# sqlalchemy 初始化MySQL数据库的连接
HOSTNAME='127.0.0.1'
PORT='3307'
DATABASE='test_db8'
USERNAME='root'
PASSWORD='root'
# mysqlclient驱动URL
MYSQL_URI = 'mysql+mysqldb://{}:{}@{}:{}/{}?charset=utf8mb4'.format(USERNAME, PASSWORD, HOSTNAME, PORT, DATABASE)

# 创建模型
model = ChatOpenAI(
    model='glm-4-0520',
    temperature=0,
    api_key=os.getenv('OPENAI_API_KEY'),
    base_url='https://open.bigmodel.cn/api/paas/v4/'
)

db = SQLDatabase.from_uri(MYSQL_URI)

create_sql = create_sql_query_chain(llm=model,db= db)

execute_sql = QuerySQLDatabaseTool(db=db) # langchain内置的工具

chain = create_sql | (lambda x: x.replace('```sql', '').replace('```','')) | execute_sql

resp = chain.invoke({'question': '请问：一共有多少个员工？'})

print(resp)