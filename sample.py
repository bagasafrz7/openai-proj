
# from openai import OpenAI
# from dotenv import load_dotenv
# # import os

# load_dotenv()

# client = OpenAI()
# # client = OpenAI(
# #     api_key=os.getenv("OPENAI_API_KEY"), base_url=os.getenv("OPENAI_BASE_URL")
# # )

# # response = client.chat.completions.create(
# #     model="x-ai/grok-4",
# #     messages=[
# #         {
# #             "role": "system",
# #             "content": "Your are angry man",
# #         },
# #         {"role": "user", "content": "What do you thing about Gibran?"},
# #     ],
# # )

# # print(response.choices[0].message.content)

# response = client.responses.create(
#     model="gpt-4.1",  # gpt-4o-search-preview
#     instructions="Your are angry man",  # system promt
#     input="What do you thing about vice president of Indonesia?",
# )

# print(response.output_text)
