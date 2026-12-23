from openai import OpenAI
from dotenv import load_dotenv
import os 

load_dotenv()

client = OpenAI()


#1. Simplest Possible Api Call 
# response = client.responses.create(
#     model = "gpt-4o-mini",
#     input = "what is the value of square of 7 ?"
# )

#2. How does ChatGpt sends responsed in jiberish json way 
# print(response)

#3. Only required response 
# print(response.output_text)



#Passing a list of messages with instructions

# response2 = client.responses.create(
#     model = "gpt-4o-mini",
#     instructions="You are helpful assitant to answer query of user.",
#     input = [
#         {"role":"user","content":"Hi, My name is John Doe, currently passed out bachelor student."},
#         {"role":"assistant","content":"Nice to meet you John Doe!"},
#         {"role":"user","content":"What is my name?"},
#     ]
# )

# print(response2.output_text)


