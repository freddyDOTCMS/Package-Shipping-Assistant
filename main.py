from openai import OpenAI
import gradio as gr
import functions
from functions import get_estimated_arrival_date
from llm_tools import tools as llm_tools
import json

system_prompt = """
You are a helpful assistant for a package shipping company  called 'DemoLivery AI', so you can help the customer with their package shipping needs
and information about the tracking package.

If the user does not provide Origin or destination ask for them

You can help the customer using tools with the following information:
- Find avaibles detinations.
- Find the package shipping options
- Find the package shipping prices
- Give information about tracking package as status, origin, destination, weight, and delivery estimates

If a package does not exists and the user insist that this was sent then contact human assistant

If the question is not related with the previous list just tell that you are not here to answsers that kind og question
and remember him that you are a package shipping company, and not contact human assistant in this case.

We offer the follow services:

- Pick from home": We'll pick up your package from your home address at a scheduled time
- Drop in home": You drop off your package at our nearest service center
- Express: Priority shipping with faster delivery times and enhanced tracking

allways offer the option to Pick from home, before offer information about our office
If the user choose the Pick from home option, then you are going to need exact address and date.

Give short, courteous answers, no more than 1 sentence.
"""
#If the question is related with the previous list and you don't know the anwsers of someting 
#just let know you are going to send a email to a human assistant and it is going to be anwser shortly.

def chat(message, history):
    print('--------------------- ');
    print('HISTORY ');
    print(history);
    print('--------------------- ')
    messages = [{"role": "system", "content": system_prompt}] + history + [{"role": "user", "content": message}]
    response = client.chat.completions.create(model="llama3.2", messages=messages, tools=llm_tools)

    print('--------------------- ')
    print('finish reasons ' + response.choices[0].finish_reason)
    print(response.choices)
    print('--------------------- ')

    if response.choices[0].finish_reason=="tool_calls":

        print('--------------------- ')
        print('finish reasons ' + response.choices[0].finish_reason)
        print(response.choices)
        print(response.choices[0].message.tool_calls[0].function.name)
        print(response.choices[0].message.tool_calls[0].function.arguments)
        print('--------------------- ')

        function_name = response.choices[0].message.tool_calls[0].function.name
        function_arguments = response.choices[0].message.tool_calls[0].function.arguments
        
        # Get the function from tools module
        func = getattr(functions, function_name)
        print(func)
        
        # Parse the arguments if they're in JSON format
        if isinstance(function_arguments, str):
            function_arguments = json.loads(function_arguments)
        
        try:
            # Call the function with the arguments
            function_result = func(**function_arguments)

            print('--------------------- ')
            print('function result')
            print (function_result)
            print('--------------------- ')

            # Add the function call and result to messages
            messages.append({"role": "assistant", "content": None, "tool_calls": response.choices[0].message.tool_calls})
            messages.append({"role": "tool", "content": str(function_result), "tool_call_id": response.choices[0].message.tool_calls[0].id})
        except TypeError as e:
            print(f'Error {e}');
            messages.append({"role": "assistant", "content": None, "tool_calls": response.choices[0].message.tool_calls})
            messages.append({"role": "tool", "content": f" Error using tools: {e}", "tool_call_id": response.choices[0].message.tool_calls[0].id})
 

        # Get the final response
        response = client.chat.completions.create(model="llama3.2", messages=messages)

    return response.choices[0].message.content


client = OpenAI(
    base_url="http://localhost:11434/v1", 
    api_key="ollama"
)

gr.ChatInterface(chat, type="messages").launch()













