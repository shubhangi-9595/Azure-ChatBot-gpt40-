import os
from dotenv import load_dotenv


def main(): 
    os.system('cls' if os.name=='nt' else 'clear')
        
    try: 
        load_dotenv()
        project_endpoint = "https://shubhangik595.services.ai.azure.com/api/projects/shubhangik595"
        model_deployment =  "gpt-4o"

        while True:
            input_text = input("Enter the prompt/type '0' to close: ")
            if input_text.lower() == "0":
                break
            if len(input_text) == 0:
                print("Please enter a prompt.")
                continue
            


    except Exception as ex:
        print(ex)

if __name__ == '__main__': 
    main()