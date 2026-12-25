from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

client = OpenAI()

# # response = client.responses.create(
# #     model = "gpt-4o-mini",
# #     input = "what is the current weather of NYC?"
# # )
# # print(response.output_text) #This says not acess to realtime data 

# #so tool calling is essential 

# def get_weather(city : str):
#     return {
#         "city" : city , 
#         "temperature" : 18, 
#         "condition" :"sunny"
#     }
    
# tool = [
#     {
#         "type" : "function" , 
#         "function" : {
#             "name" : "get_weather",
#             "description": "Get current weather for a city",
#             "parameters" : {
#                 "type" : "object" , 
#                 "properties" : {
#                     "city" : {"type" : "string" , "description" : "city name"}
#                 }, 
#                 "required" : ["city"]
#             }
#         }
#     }
# ]

# weather_response = client.responses.create(
#     model = "gpt-4o-mini", 
#     input = "Give the current weather condition of NYC.",
#     tools= tool
# )

# print("TYPE:", type(weather_response))
# # TYPE: <class 'openai.types.responses.response.Response'>

# print("OUTPUT TEXT:", repr(weather_response.output_text))
# # OUTPUT TEXT: ''

# print("OUTPUT LIST LEN:", len(weather_response.output))
# # OUTPUT LIST LEN: 1

# for item in weather_response.output:
#     print("ITEM TYPE:", type(item))
#     # ITEM TYPE: <class 'openai.types.responses.response_function_tool_call.ResponseFunctionToolCall'>

#     print("  id:", item.id, type(item.id))
#     #   id: fc_abc123 <class 'str'>

#     print("  call_id:", item.call_id, type(item.call_id))
#     #   call_id: call_abc123 <class 'str'>

#     print("  type:", item.type, type(item.type))
#     #   type: function_call <class 'str'>

#     print("  name:", item.name, type(item.name))
#     #   name: get_weather <class 'str'>

#     print("  arguments:", item.arguments, type(item.arguments))
#     #   arguments: {"city": "NYC"} <class 'str'>


# weather_response = {
#     "id": "resp_67a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2",
#     "object": "response",
#     "created_at": 1735000000,
#     "status": "completed",
#     "model": "gpt-4o-mini",
#     "output": [
#         {
#             "id": "fc_67a8b9c0d1e2f3a4b5c6d7e8f9a0b1c2",
#             "type": "function_call",
#             "status": "completed",
#             "call_id": "call_9f3e2d1c0b9a8f7e6d5c4b3a2f1e0d9c",
#             "name": "get_weather",
#             "arguments": "{\"city\": \"NYC\"}"
#         }
#     ],
#     "parallel_tool_calls": True,
#     "tool_choice": "auto",
#     "tools": [
#         {
#             "type": "function",
#             "name": "get_weather",
#             "description": "Get current weather for a city",
#             "parameters": {
#                 "type": "object",
#                 "properties": {
#                     "city": {"type": "string", "description": "city name"}
#                 },
#                 "required": ["city"],
#                 "additionalProperties": False
#             },
#             "strict": False
#         }
#     ],
#     "usage": {
#         "input_tokens": 62,
#         "output_tokens": 17,
#         "total_tokens": 79,
#         "input_tokens_details": {"cached_tokens": 0},
#         "output_tokens_details": {"reasoning_tokens": 0}
#     },
#     "error": None,
#     "incomplete_details": None,
#     "instructions": None,
#     "metadata": {},
#     "temperature": 1.0,
#     "top_p": 1.0,
#     "max_output_tokens": None,
#     "previous_response_id": None,
#     "reasoning": {"effort": None, "summary": None},
#     "store": True,
#     "text": {"format": {"type": "text"}},
#     "truncation": "disabled",
#     "user": None
# }