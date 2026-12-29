from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from  dotenv import load_dotenv
import os 

load_dotenv()

#intialize the Chat Model


#for simple testing purpose 
#we have used the chatModel () function to just getting the output from the LLM
def chatModel():
    api_key = os.environ.get("GROQ_KEY")
    if not api_key:
        raise ValueError("GROQ_KEY was not found in your environment or .env file.")

    llm = init_chat_model(
        api_key=api_key,
        model_provider="groq",
        model="openai/gpt-oss-120b",
        temperature=0.7
    )
    response = llm.invoke("what is python? in two words")
    print(response.content)



## in this function going to values from Human 
## In this function we are going to pass list of message in which included (System Message, Human Message)
def chatModel_userPrompt(humanmsg:list):
    api_key = os.environ.get("GROQ_KEY")
    if not api_key:
        raise ValueError("GROQ_KEY was not found in your environment or .env file.")

    llm = init_chat_model(
        api_key=api_key,
        model_provider="groq",
        model="openai/gpt-oss-120b",
        temperature=0.7
    )
    response = llm.invoke(humanmsg)
    print(response.content)

######################################## Main Function Starts
######################################## Main Function Starts
######################################## Main Function Starts
######################################## Main Function Starts
######################################## Main Function Starts
######################################## Main Function Starts

if __name__ == "__main__": 
    #Calling the initial function 
    #chatModel() 

    #passing human and system message to LLM 
    message = [
        # system message means, how AI should behave (in this scenario mention Teacher so LLM going to behave like that)" 
        SystemMessage(content="you are a best teacher, answer simply"),
        #Human message is going to get actual question from the user 
        HumanMessage(content="What is langchain?")
    ]

    chatModel_userPrompt(message)