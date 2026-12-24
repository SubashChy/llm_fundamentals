from openai import OpenAI
from dotenv import load_dotenv
from pydantic import BaseModel
load_dotenv()

client = OpenAI()

#---1. Structure output from llm ---------
# response1 = client.responses.create(
#     model = "gpt-4o-mini",
#     instructions = "You are a helpful assistant.",
#     input= "Give me the name , age and place of a fictional person."
# )

# print(response1.output_text) # this gives output but data type is string 
# print(type(response1.output_text))


#2. Naive fix i.e ask for json in prompt 
# response2 = client.responses.create(
#     model = "gpt-4o-mini",
#     instructions = "You are a helpful assistant.",
#     input= "Give me the name , age and place of a fictional person.Give response in JSON format."
# )
# print(response2.output_text)
# print(type(response2.output_text))

"""
Problem with Prompt-Based JSON Output
Although the model returned JSON when instructed through the prompt, there are some limitations:

Unreliable JSON formatting: The model may wrap the JSON response inside Markdown code fences, such as ```json ... ```. 
This makes direct JSON parsing with json.loads() fail.
Inconsistent output structure: The model may add unexpected fields, omit required fields, or change key names.
Model-dependent behavior: Smaller models may be less consistent when following formatting instructions, especially when the prompt is complex.
Conclusion: Prompt-based JSON generation is not reliable enough for production applications where a consistent output structure is required.

We should use OpenAI's Structured Outputs feature to enforce a predefined JSON schema.
"""

#to fix this use pydantic module 
#------What is pydantic ? ------------
#Pydantic lets us define exact shape of date we expect 
#each field has a name and data ype 

#when we pass text_format = Person  , the sdk converts this class into a 
#JSON schema and sents to OpenAI's server. The model is constrained 
#at the servel level to only return json matching this schema 


#---------Key Difference -------------
#"Respond in json" is a suggestion , that model can ignore 
#text_format = class  a guarantedd enforcement before response reaches to end user 

class Person(BaseModel):
    name :str
    age : int
    city :str

person = client.responses.parse(
    model = "gpt-4o-mini",
    instructions = "You are a helpful assistant.",
    input= "Give me the name , age and place of a fictional person.",
    text_format = Person
)
print(person)
print(type(person))
print(person.output_parsed)
print(type(person.output_parsed))
print(person.name)
print(person.age)
print(person.city)


"""
person stores the complete OpenAI API response object.

person.output_parsed extracts the parsed Pydantic object.

person.output_parsed.name accesses the person's name.

person.output_parsed.age accesses the person's age.

person.output_parsed.city accesses the person's city.

Important: person is not itself a Pydantic object. person.output_parsed is the Pydantic object.
"""



