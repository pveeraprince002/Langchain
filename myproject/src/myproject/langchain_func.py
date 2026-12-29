from langchain.chat_models import init_chat_model
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.prompts import PromptTemplate
from  dotenv import load_dotenv
import os 

load_dotenv()

#intialize the Chat Model
class LLMMessageSystem:

    llm = None
    api_key = None
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        
        self.api_key = os.environ.get("GROQ_KEY")

        if not self.api_key:
            raise ValueError("GROQ_KEY was not found in your environment or .env file.")
        
        self.llm = init_chat_model(
            api_key=self.api_key,
            model_provider="groq",
            model="openai/gpt-oss-120b",
            temperature=0.7
        )

    #for simple testing purpose 
    #we have used the chatModel () function to just getting the output from the LLM
    def chatModel(self):
        response = self.llm.invoke("what is python? in two words")
        print(response.content)


    ## in this function going to values from Human 
    ## In this function we are going to pass list of message in which included (System Message, Human Message)

    def chatModel_userPrompt(self,humanmsg:list):
        response = self.llm.invoke(humanmsg)
        print(response.content)

    ## in this function going to values from Human 
    ## In this function we are going to pass list of message in which included (System Message, Human Message)
    def chatModel_promptTemplate(self,prompt): 
        response = self.llm.invoke(prompt)
        print(response.content)

######################################## Main Function Starts
######################################## Main Function Starts
######################################## Main Function Starts

if __name__ == "__main__": 

    #initailize the Class 
    chatApi = LLMMessageSystem()

    #Calling the initial function 
    #chatModel() 

    #passing human and system message to LLM 
    #message = [
    #    # system message means, how AI should behave (in this scenario mention Teacher so LLM going to behave like that)" 
    #    SystemMessage(content="you are a best teacher, answer simply"),
    #    #Human message is going to get actual question from the user 
    #    HumanMessage(content="What is langchain?")
    #]

    #chatApi.chatModel_userPrompt(message)

    ##Passing message to LLM using prompt template 
    dynamicPrompt = PromptTemplate.from_template("i need to know who is the ceo of {org}")
    final_prompt = dynamicPrompt.invoke({"org":"Google"})
    print("FINAL PROMPT : ", final_prompt)
    chatApi.chatModel_promptTemplate(final_prompt)
    