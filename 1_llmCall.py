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



#Adding system prompt , temperature , max_tokens 
# response3 = client.responses.create(
#     model  = "gpt-4o-mini",
#     instructions = "You are an comedian who makes jokes?",
#     input = "Why did programmer quit his job?",
#     temperature= 0.7 ,
#     max_output_tokens= 100
# )

# print(response3.output_text)
# print(f"Input tokens : {response3.usage.input_tokens}")
# print(f"Ouput tokens : {response3.usage.output_tokens}")
# print(f"Total tokens : {response3.usage.total_tokens}")



#now streaming every word predicted like in chatgpt interface 
# stream_word = client.responses.create(
#     model = "gpt-4o-mini",
#     instructions="You are a comedian?",
#     input="why did programmer quit his job?",
#     stream= True
# )

# for word in stream_word:
#     print(word) # prints whole response object 

# so use event type 
# for event in stream_word:
#     if event.type == "response.output_text.delta":
#         print(event.delta, end = "", flush = True)