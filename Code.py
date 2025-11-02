# %%
from openai import OpenAI
from dotenv import load_dotenv
import openai
load_dotenv()

# %%
def llm(user_query: str, prompt):

    examples = [{"role" : "system", "content" : prompt} , {"role" : "user", "content" : user_query}]
    chat_completion = openai.chat.completions.create(model = "gpt-4-turbo", seed = 123,
          messages = examples,  max_tokens = 2000)
    outputs = chat_completion.choices[0].message.content
    return outputs

# %%
info=[
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 3}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 4}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"number_of_random_variables": 5}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["Z", "Y", "X"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{"names_of_random_variables": ["A", "B", "C", "D", "E"]}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [["Z is independent of Y"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [["Z is independent of Y"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [["Z is independent of Y"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [["Z is independent of Y"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"]],
  "Unconditional Independencies": [["Z is independent of X"], ["Y is independent of X"]],
  "Conditional Independencies": [["Z is independent of X given Y"], ["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"]],
  "Unconditional Independencies": [["Z is independent of X"], ["Y is independent of X"]],
  "Conditional Independencies": [["Z is independent of X given Y"], ["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"]],
  "Unconditional Independencies": [["Z is independent of X"], ["Y is independent of X"]],
  "Conditional Independencies": [["Z is independent of X given Y"], ["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"]],
  "Unconditional Independencies": [["Z is independent of X"], ["Y is independent of X"]],
  "Conditional Independencies": [["Z is independent of X given Y"], ["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["Z is not independent of Y"], ["Z is not independent of X"], ["Y is not independent of X"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["Y is independent of X given Z"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A and C are independent given B"], ["B and C are independent given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["B is not independent of C"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of D"], ["B is independent of D"], ["C is independent of D"]],
  "Conditional Independencies": [["A is independent of B given D"], ["A is independent of D given B"], ["A is independent of D given B and C"], ["A is independent of D given C"], ["B is independent of D given A"], ["B is independent of D given A and C"], ["B is independent of D given C"], ["C is independent of D given A"], ["C is independent of D given A and B"], ["C is independent of D given B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["A is independent of C given B"], ["B is independent of C given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["C is independent of D given A and B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of C given B"], ["B is independent of D given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["A is independent of D given B and C"], ["A is independent of D given C"], ["B is independent of D given A and C"], ["B is independent of D given C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A", "B is independent of D given C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A", "B is independent of D given C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["B is independent of C given A"], ["B is independent of C given A and D"], ["B is independent of D given A"], ["B is independent of D given A and C"], ["C is independent of D given A"], ["C is independent of D given A and B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["C is independent of D given A and B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A and C are independent given B"], ["B and C are independent given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A and C are independent given B"], ["B and C are independent given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A and C are independent given B"], ["B and C are independent given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of D"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["A is independent of C given B"], ["B is independent of C given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["C is independent of D given A and B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of C given B"], ["B is independent of D given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["B is independent of C given A"], ["B is independent of C given A and E"], ["C is independent of E given A"], ["C is independent of E given A and B"], ["C is independent of E given A, B and D"], ["D is independent of E given A and B"], ["D is independent of E given A, B and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["A is independent of D given B and C"], ["A is independent of D given B, C and E"], ["A is independent of D given C"], ["A is independent of D given C and E"], ["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of D given C"], ["B is independent of D given C and E"], ["C is independent of E given A and B"], ["C is independent of E given A, B and D"], ["D is independent of E given A and B"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"], ["D is independent of E given B and C"], ["D is independent of E given C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of D"], ["A is not independent of E"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A and B are independent given C"], ["A and C are independent given B"], ["B and C are independent given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of D"], ["A is not independent of E"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["A is independent of C given B"], ["B is independent of C given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of D"], ["A is not independent of E"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of C"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["A is independent of C given B"], ["B is independent of C given A"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": []
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["A is independent of D given B and C"], ["A is independent of D given B, C and E"], ["A is independent of D given C"], ["A is independent of D given C and E"], ["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of D given C"], ["B is independent of D given C and E"], ["C is independent of E given A and B"], ["C is independent of E given A, B and D"], ["D is independent of E given A and B"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"], ["D is independent of E given B and C"], ["D is independent of E given C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of D given B and C"], ["A is independent of D given B, C and E"], ["B is independent of C given A"], ["B is independent of C given A and E"], ["B is independent of E given A"], ["B is independent of E given A and C"], ["B is independent of E given A, C and D"], ["B is independent of E given A and D"], ["C is independent of E given A"], ["C is independent of E given A and B"], ["C is independent of E given A, B and D"], ["C is independent of E given A and D"], ["D is independent of E given A"], ["D is independent of E given A and B"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"], ["D is independent of E given B and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of E given A and C"], ["B is independent of E given A, C and D"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of E"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of D"], ["B is independent of D"], ["C is independent of D"]],
  "Conditional Independencies": [["A and B are independent given D"], ["A and D are independent given B"], ["A and D are independent given B and C"], ["A and D are independent given C"], ["B and D are independent given A"], ["B and D are independent given A and C"], ["B and D are independent given C"], ["C and D are independent given A"], ["C and D are independent given A and B"], ["C and D are independent given B"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["A and D are independent given B and C"], ["A and D are independent given B, C and E"], ["A and D are independent given C"], ["A and D are independent given C and E"], ["A and E are independent given B and C"], ["A and E are independent given B, C and D"], ["A and E are independent given B and D"], ["A and E are independent given C"], ["A and E are independent given C and D"], ["A and E are independent given D"], ["B and D are independent given A and C"], ["B and D are independent given A, C and E"], ["B and D are independent given C"], ["B and D are independent given C and E"], ["B and E are independent given A and C"], ["B and E are independent given A, C and D"], ["B and E are independent given A and D"], ["B and E are independent given C"], ["B and E are independent given C and D"], ["B and E are independent given D"], ["C and E are independent given A, B and D"], ["C and E are independent given A and D"], ["C and E are independent given B and D"], ["C and E are independent given D"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["C is not independent of D"], ["C is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["A is independent of D"], ["B is independent of E"], ["D is independent of E"]],
  "Conditional Independencies": [["A and B are independent given D"], ["A and B are independent given D and E"], ["A and B are independent given E"], ["A and D are independent given B"], ["A and D are independent given B and C"], ["A and D are independent given B, C and E"], ["A and D are independent given B and E"], ["A and D are independent given E"], ["B and E are independent given A"], ["B and E are independent given A and C"], ["B and E are independent given A, C and D"], ["B and E are independent given A and D"], ["B and E are independent given D"], ["C and D are independent given A and B"], ["C and D are independent given A, B and E"], ["C and D are independent given B"], ["C and D are independent given B and E"], ["C and E are independent given A"], ["C and E are independent given A and B"], ["C and E are independent given A, B and D"], ["C and E are independent given A and D"], ["D and E are independent given A"], ["D and E are independent given A and B"], ["D and E are independent given A, B and C"], ["D and E are independent given A and C"], ["D and E are independent given B"], ["D and E are independent given B and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"], ["B is independent of C"]],
  "Conditional Independencies": [["A is independent of B given C"], ["B is independent of C given A"], ["C is independent of E given A, B and D"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of D given B and C"], ["B is independent of E given A, C and D"], ["B is independent of E given A and D"], ["C is independent of E given A, B and D"], ["C is independent of E given A and D"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of D given B and C"], ["B is independent of E given A, C and D"], ["B is independent of E given A and D"], ["C is independent of E given A, B and D"], ["C is independent of E given A and D"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of B"], ["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [],
  "Conditional Independencies": [["A is independent of D given B and C"], ["B is independent of E given A, C and D"], ["B is independent of E given A and D"], ["C is independent of E given A, B and D"], ["C is independent of E given A and D"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of E given A and C"], ["B is independent of E given A, C and D"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of E given A and C"], ["B is independent of E given A, C and D"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"]]
  }
}
,
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["A is not independent of C"], ["A is not independent of D"], ["A is not independent of E"], ["B is not independent of C"], ["B is not independent of D"], ["B is not independent of E"], ["C is not independent of D"], ["C is not independent of E"], ["D is not independent of E"]],
  "Unconditional Independencies": [["A is independent of B"]],
  "Conditional Independencies": [["B is independent of D given A and C"], ["B is independent of D given A, C and E"], ["B is independent of E given A and C"], ["B is independent of E given A, C and D"], ["D is independent of E given A, B and C"], ["D is independent of E given A and C"]]
  }
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
 {
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
 {
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 0},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 1},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 1},
  "Y": {"Z": 0, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 0},
  "C": {"A": 0, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 0, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 0},
  "C": {"A": 0, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0},
  "C": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 1},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "E": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0},
  "D": {"A": 0, "B": 1, "C": 0, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "C": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["X", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {"Z": [["Y", "X"]]}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]]
}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]],
"Y": [["Z", "X"]],
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"Z": [["Y", "X"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"B": [["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"B": [["C", "D"]],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "C"]],
"C": [["B", "D"]],
"D": [["A", "C"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"], ["A", "D"], ["B", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"B": [["C", "D"]],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [ ["C", "D"]],
"B": [ ["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"B": [["C", "D"]],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["B", "D"]],
"B": [["A", "C"]],
"C": [["B", "D"]],
"D": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"]],
"B": [["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"B":["D", "E"],
"C": ["A", "D"],
"D": [["A", "B"], ["A", "C"], ["B", "C"]],
"E": ["A", "B"],
}
}
,
{
"All Pairs": {
"A": [["C", "E"]],
"B": [["C", "E"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["D", "E"]],
"B": [["D", "E"]],
"C": [["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["D", "E"]],
"B": [["D", "E"]],
"C": [["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["D", "E"]],
"B": [["D", "E"]],
"C": [["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"B": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"B": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"B": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "E"]],
"B": [["C", "E"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [["B", "C"], ["B", "E"], ["C", "E"]],
"B": [["A", "D"]],
"C": [["A", "D"]],
"D": [["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "C"]],
"E": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "E"]],
"B": [["C", "E"]],
"C": [["A", "B"], ["A", "E"], ["B", "E"]],
"E": [["A", "B"], ["A", "C"], ["A", "D"], ["B", "C"], ["B", "D"], ["C", "D"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"], ["A", "D"],["B", "D"]],
"D": [["C", "E"]]
}
}
,
{
"All Pairs": {
"A": [["C", "E"]],
"B": [["C", "D"]],
"C": [["A", "B"]],
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"],["D", "E"]],
"B": [["D", "E"]],
"D": [["A", "B"], ["A", "C"], ["A", "E"], ["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "B"], ["A", "D"], ["B", "D"]]
}
}
,
{
"All Pairs": {
"A": [["B", "C"], ["B", "E"], ["C", "E"]],
"B": [["A", "C"], ["A", "D"], ["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "D"]]
}
}
,
{
"All Pairs": {
"A": [["B", "C"], ["B", "E"], ["C", "E"]],
"B": [["A", "C"], ["A", "D"], ["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "D"]]
}
}
,
{
"All Pairs": {
"A": [["B", "C"], ["B", "E"], ["C", "E"]],
"B": [["A", "C"], ["A", "D"], ["C", "D"]],
"C": [["A", "B"], ["A", "D"], ["B", "D"]],
"D": [["B", "C"], ["B", "E"], ["C", "E"]],
"E": [["A", "D"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "C"]],
"E": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "C"]],
"E": [["A", "C"]]
}
}
,
{
"All Pairs": {
"A": [["C", "D"], ["C", "E"], ["D", "E"]],
"C": [["A", "B"], ["A", "D"], ["A", "E"], ["B", "D"], ["B", "E"], ["D", "E"]],
"D": [["A", "C"]],
"E": [["A", "C"]]
}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {
"X": [["Z", "Y"]]
}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {
"Z": []
}
}
,
{
"All Pairs": {
"Z": []
}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {
"Z": [],
"Y": [],
"X": []
}
}
,
{
"All Pairs": {
"Z": []
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"D": [["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"D": [["A", "B"],["A", "C"],["B", "C"],]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": []
}
}
,
{
"All Pairs": {
"C": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": []
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": []
}
}
,
{
"All Pairs": {
"A": []
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": []
}
}
,
{
"All Pairs": {
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"D": [["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"D": [["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"D": [["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"D": [["A", "B"], ["A", "C"],["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": []
}
}
,
{
"All Pairs": {
"C": [["A", "B"]],
"D": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"D": [["A", "B"], ["B", "C"]],
"E": [["A", "B"]]
,
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [["A", "B"], ["A", "C"], ["B", "C"]],
"E": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [["A", "B"], ["A", "C"], ["B", "C"]],
"E": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [["A", "B"], ["A", "C"], ["B", "C"]],
"E": [["A", "B"], ["A", "C"], ["B", "C"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"D": [["A", "B"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"D": []
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [["A", "B"]],
"E": [["A", "B"], ["B", "D"],["C", "D"]]
}
}
,
{
"All Pairs": {
"C": [["A", "B"]],
"D": []
}
}
,
{
"All Pairs": {
"C": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"D": [["A", "B"],["B", "C"]],
"E": [["A", "B"]]
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"B": [],
"C": [],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": [],
"E": []
}
}
,
{
"All Pairs": {
"A": [],
"C": [["A", "B"]],
"D": [],
"E": []
}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 0},
  "Y": {"Z": 0, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 0},
  "Y": {"Z": 0, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 0},
  "Y": {"Z": 0, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 0, "X": 0},
  "Y": {"Z": 0, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 0},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 0, "Y": 0, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 1},
  "X": {"Z": 1, "Y": 1, "X": 0}
}
,
{
  "Z": {"Z": 0, "Y": 1, "X": 1},
  "Y": {"Z": 1, "Y": 0, "X": 0},
  "X": {"Z": 1, "Y": 0, "X": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 0},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 0},
  "C": {"A": 0, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 0, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
 {
  "A": {"A": 0, "B": 0, "C": 0, "D": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 0},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 0},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 0},
  "B": {"A": 1, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0},
  "D": {"A": 1, "B": 1, "C": 0, "D": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 0, "D": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 0},
  "C": {"A": 0, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0},
  "C": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0},
  "D": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "E": {"A": 1, "B": 1, "C": 1, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 1},
  "E": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 0, "E": 0},
  "D": {"A": 0, "B": 1, "C": 0, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 0, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 1, "D": 0, "E": 0},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "D": {"A": 1, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "B": {"A": 1, "B": 0, "C": 1, "D": 1, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 0},
  "D": {"A": 0, "B": 1, "C": 1, "D": 0, "E": 1},
  "E": {"A": 1, "B": 0, "C": 0, "D": 1, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "A": {"A": 0, "B": 0, "C": 0, "D": 1, "E": 1},
  "B": {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0},
  "C": {"A": 1, "B": 1, "C": 0, "D": 1, "E": 1},
  "D": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0},
  "E": {"A": 1, "B": 0, "C": 1, "D": 0, "E": 0}
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "No."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "Yes."
}
,
{
  "Choice_of_Answers": "No."
}
]

# %%
inputs=[
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "Y directly causes X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with X. Y correlates with X. However, Z is independent of Y.", "Hypothesis": "Z directly causes X.",
  "label": 1,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of X\nY is not independent of X\nZ is independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with X. Y correlates with X. However, Z is independent of Y.", "Hypothesis": "Y directly causes X.",
  "label": 1,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of X\nY is not independent of X\nZ is independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with X. Y correlates with X. However, Z is independent of Y.", "Hypothesis": "There exists at least one collider i.e., common effect of Y and Z.",
  "label": 1,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of X\nY is not independent of X\nZ is independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with X. Y correlates with X. However, Z is independent of Y.", "Hypothesis": "X is a cause for Z, but not a direct one.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of X\nY is not independent of X\nZ is independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X. However, Y and X are independent given Z.", "Hypothesis": "Z directly causes Y.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X",
  "ind. 1": "Y and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "Y causes something else which causes Z.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nZ is not independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "Y directly causes Z.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "There exists at least one confounder i.e., common cause of Z and X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nZ is not independent of Y"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X. However, Y and X are independent given Z.", "Hypothesis": "Y directly causes X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nZ is not independent of Y",
  "ind. 1": "Y and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X. However, Y and X are independent given Z.", "Hypothesis": "Z is a cause for Y, but not a direct one.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nZ is not independent of Y",
  "ind. 1": "Y and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X. However, Y and X are independent given Z.", "Hypothesis": "X directly causes Z.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nZ is not independent of Y",
  "ind. 1": "Y and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. However, Z is independent of X. Z and X are independent given Y. Y is independent of X. Y and X are independent given Z.", "Hypothesis": "Y directly causes X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ  is independent of X\nY is independent of X\n",
  "ind. 1": "Z and X are independent given Y\nY and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. However, Z is independent of X. Z and X are independent given Y. Y is independent of X. Y and X are independent given Z.", "Hypothesis": "Z directly causes X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ  is independent of X\nY is independent of X\n",
  "ind. 1": "Z and X are independent given Y\nY and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. However, Z is independent of X. Z and X are independent given Y. Y is independent of X. Y and X are independent given Z.", "Hypothesis": "X directly causes Z.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ  is independent of X\nY is independent of X\n",
  "ind. 1": "Z and X are independent given Y\nY and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. However, Z is independent of X. Z and X are independent given Y. Y is independent of X. Y and X are independent given Z.", "Hypothesis": "Z is a cause for X, but not a direct one.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "ZZ is not independent of Y\nZ  is independent of X\nY is independent of X\n",
  "ind. 1": "Z and X are independent given Y\nY and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "There exists at least one confounder i.e., common cause of Z and X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X.", "Hypothesis": "There exists at least one collider i.e., common effect of Z and X.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X"
 },
 {
  "input": "Premise: Suppose there is a closed system of 3 variables, Z, Y and X. All the statistical relations among these 3 variables are as follows: Z correlates with Y. Z correlates with X. Y correlates with X. However, Y and X are independent given Z.", "Hypothesis": "Y directly causes Z.",
  "label": 0,
  "R.V.s": "3\nX\nY\nZ",
  "ind. 0": "Z is not independent of Y\nZ is not independent of X\nY is not independent of X",
  "ind. 1": "Y and X are independent given Z"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with D. B correlates with D. C correlates with D. However, A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "A and B together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of C\nB is independent of C",
  "ind. 1": "A and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. B correlates with C. However, A is independent of B. A and B are independent given D. A is independent of D. A and D are independent given B. A and D are independent given B and C. A and D are independent given C. B is independent of D. B and D are independent given A. B and D are independent given A and C. B and D are independent given C. C is independent of D. C and D are independent given A. C and D are independent given A and B. C and D are independent given B.", "Hypothesis": "A and B together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is independent of B\nA is independent of D\nB is independent of D\nC is independent of D",
  "ind. 1": "A and B are independent given D\nA and D are independent given B\nA and D are independent given C\nB and D are independent given A\nB and D are independent given C\nC and D are independent given A\nC and D are independent given B",
  "ind. 2": "A and D are independent given B, C\nB and D are independent given A, C\nC and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B.", "Hypothesis": "A and B together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nC is not independent of D\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with D. B correlates with D. C correlates with D. However, A is independent of B. A and B are independent given C. A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "B and C together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of B\nA is independent of C\nB is independent of C",
  "ind. 1": "A and B are independent given C\nA and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. C and D are independent given A and B.", "Hypothesis": "A and B together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "C and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A and C are independent given B. B and D are independent given A and C.", "Hypothesis": "A and C together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D",
  "ind. 1": "A and C are independent given B",
  "ind. 2": "B and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. A and D are independent given B and C. A and D are independent given C. B and D are independent given A and C. B and D are independent given C.", "Hypothesis": "A and B together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 1": "A and D are independent given C\nB and D are independent given C",
  "ind. 2": "A and D are independent given B, C\nB and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. B and D are independent given A and C.", "Hypothesis": "A and C together cause some other variables.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "B and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. B and D are independent given A and C.", "Hypothesis": "B and C together cause some other variables.",
  "label": 0,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "B and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, B and C are independent given A. B and C are independent given A and D. B and D are independent given A. B and D are independent given A and C. C and D are independent given A. C and D are independent given A and B.", "Hypothesis": "C and D together cause some other variables.",
  "label": 0,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D",
  "ind. 1": "B and C are independent given A\nB and D are independent given A\nC and D are independent given A",
  "ind. 2": "B and C are independent given A, D\nB and D are independent given A, C\nA and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. C and D are independent given A and B.", "Hypothesis": "Some variables causes both C and D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "C and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. B and D are independent given A and C.", "Hypothesis": "Some variables causes both C and D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "B and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B.", "Hypothesis": "Some variables causes both C and D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with D. B correlates with D. C correlates with D. However, A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "A directly affects D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of C\nB is independent of C",
  "ind. 1": "A and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with D. B correlates with D. C correlates with D. However, A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "B directly affects D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of C\nB is independent of C",
  "ind. 1": "A and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with D. B correlates with D. C correlates with D. However, A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "C directly affects D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of C\nB is independent of C",
  "ind. 1": "A and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with D. B correlates with D. C correlates with D. However, A is independent of B. A and B are independent given C. A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "A directly affects D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of D\nB is not independent of D\nC is not independent of D\nA is independent of C\nB is independent of C",
  "ind. 1": "A and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B. C and D are independent given A and B.", "Hypothesis": "A directly affects C.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B",
  "ind. 2": "C and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with B. A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A and C are independent given B. B and D are independent given A and C.", "Hypothesis": "C directly affects D.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D",
  "ind. 1": "A and C are independent given B",
  "ind. 2": "B and D are independent given A, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 4 variables, A, B, C and D. All the statistical relations among these 4 variables are as follows: A correlates with C. A correlates with D. B correlates with C. B correlates with D. C correlates with D. However, A is independent of B.", "Hypothesis": "A directly affects C.",
  "label": 1,
  "R.V.s": "\n4\nA\nB\nC\nD",
  "ind. 0": "A is not independent of C\nA is not independent of D\nB is not independent of C\nB is not independent of D\nC is not independent of D\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given C. B is independent of C. B and C are independent given A. B and C are independent given A and E. C and E are independent given A. C and E are independent given A and B. C and E are independent given A, B and D. D and E are independent given A and B. D and E are independent given A, B and C.", "Hypothesis": "B directly affects E.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B\nB is independent of C",
  "ind. 1": "A and B are independent given C\nB and C are independent given A\nC and E are independent given A",
  "ind. 2": "B and C are independent given A, E\nC and E are independent given A, B\nD and E are independent given A, B",
  "ind. 3": "C and E are independent given A, B, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and D are independent given B and C. A and D are independent given B, C and E. A and D are independent given C. A and D are independent given C and E. B and D are independent given A and C. B and D are independent given A, C and E. B and D are independent given C. B and D are independent given C and E. C and E are independent given A and B. C and E are independent given A, B and D. D and E are independent given A and B. D and E are independent given A, B and C. D and E are independent given A and C. D and E are independent given B and C. D and E are independent given C.", "Hypothesis": "B directly affects C.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 1": "A and D are independent given C\nB and D are independent given C\nD and E are independent given C",
  "ind. 2": "A and D are independent given B, C\nA and D are independent given C, E\nB and D are independent given A, C\nB and D are independent given C, E\nC and E are independent given A, B\nD and E are independent given A, B\nD and E are independent given A, C\nD and E are independent given B, C",
  "ind. 3": "A and D are independent given B, C, E\nB and D are independent given A, C, E\nC and E are independent given A, B, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with D. A correlates with E. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given C. A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "A directly affects D",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of D\nA is not independent of E\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B\nB is independent of C",
  "ind. 1": "A and B are independent given C\nA and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with D. A correlates with E. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given C. A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "B directly affects E.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of D\nA is not independent of E\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B\nA is independent of C\nB is independent of C",
  "ind. 1": "A and B are independent given C\nA and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with D. A correlates with E. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given C. A is independent of C. A and C are independent given B. B is independent of C. B and C are independent given A.", "Hypothesis": "C directly affects E.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of D\nA is not independent of E\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B\nA is independent of C\nB is independent of C",
  "ind. 1": "A and B are independent given C\nA and C are independent given B\nB and C are independent given A"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B.", "Hypothesis": "A directly affects C.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B.", "Hypothesis": "A directly affects E.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B.", "Hypothesis": "B directly affects C.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and D are independent given B and C. A and D are independent given B, C and E. A and D are independent given C. A and D are independent given C and E. B and D are independent given A and C. B and D are independent given A, C and E. B and D are independent given C. B and D are independent given C and E. C and E are independent given A and B. C and E are independent given A, B and D. D and E are independent given A and B. D and E are independent given A, B and C. D and E are independent given A and C. D and E are independent given B and C. D and E are independent given C.", "Hypothesis": "C and D together cause some other variables.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 1": "A and D are independent given C\nB and D are independent given C\nD and E are independent given C",
  "ind. 2": "A and D are independent given B, C\nA and D are independent given C, E\nB and D are independent given A, C\nB and D are independent given C, E\nC and E are independent given A, B\nD and E are independent given A, B\nD and E are independent given A, C\nD and E are independent given B, C",
  "ind. 3": "A and D are independent given B, C, E\nB and D are independent given A, C, E\nC and E are independent given A, B, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with B. A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A and D are independent given B and C. A and D are independent given B, C and E. B and C are independent given A. B and C are independent given A and E. B and E are independent given A. B and E are independent given A and C. B and E are independent given A, C and D. B and E are independent given A and D. C and E are independent given A. C and E are independent given A and B. C and E are independent given A, B and D. C and E are independent given A and D. D and E are independent given A. D and E are independent given A and B. D and E are independent given A, B and C. D and E are independent given A and C. D and E are independent given B and C.", "Hypothesis": "B and D together cause some other variables.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 1": "A and D are independent given C\nB and D are independent given C\nD and E are independent given C",
  "ind. 2": "A and D are independent given B, C\nA and D are independent given C, E\nB and D are independent given A, C\nB and D are independent given C, E\nC and E are independent given A, B\nD and E are independent given A, B\nD and E are independent given A, C\nD and E are independent given B, C",
  "ind. 3": "A and D are independent given B, C, E\nB and D are independent given A, C, E\nC and E are independent given A, B, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. B and D are independent given A and C. B and D are independent given A, C and E. B and E are independent given A and C. B and E are independent given A, C and D. D and E are independent given A, B and C. D and E are independent given A and C.", "Hypothesis": "C and D together cause some other variables.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 2": "B and D are independent given A, C\nB and E are independent given A, C\nD and E are independent given A, C",
  "ind. 3": "B and D are independent given A, C, E\nB and D are independent given A, C, E\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with E. B correlates with C. B correlates with E. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given D. A is independent of D. A and D are independent given B. A and D are independent given B and C. A and D are independent given C. B is independent of D. B and D are independent given A. B and D are independent given A and C. B and D are independent given C. C is independent of D. C and D are independent given A. C and D are independent given A and B. C and D are independent given B.", "Hypothesis": "A and C together cause some other variables.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of E\nB is not independent of C\nB is not independent of E\nC is not independent of E\nD is not independent of E\nA is independent of B\nA is independent of D\nB is independent of D\nC is independent of D",
  "ind. 1": "A and B are independent given D\nA and D are independent given B\nA and D are independent given C\nB and D are independent given A\nB and D are independent given C\nC and D are independent given A\nC and D are independent given B",
  "ind. 2": "A and D are independent given B, C\nB and D are independent given A, C\nC and D are independent given A, B"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and D are independent given B and C. A and D are independent given B, C and E. A and D are independent given C. A and D are independent given C and E. A and E are independent given B and C. A and E are independent given B, C and D. A and E are independent given B and D. A and E are independent given C. A and E are independent given C and D. A and E are independent given D. B and D are independent given A and C. B and D are independent given A, C and E. B and D are independent given C. B and D are independent given C and E. B and E are independent given A and C. B and E are independent given A, C and D. B and E are independent given A and D. B and E are independent given C. B and E are independent given C and D. B and E are independent given D. C and E are independent given A, B and D. C and E are independent given A and D. C and E are independent given B and D. C and E are independent given D.", "Hypothesis": "A influences D through some mediators.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 1": "A and D are independent given C\nA and E are independent given C\nA and E are independent given D\nB and D are independent given C\nB and E are independent given C\nB and E are independent given D\nC and E are independent given E",
  "ind. 2": "A and D are independent given B, C\nA and D are independent given C, E\nA and E are independent given B, C\nA and E are independent given B, D\nA and E are independent given C, D\nB and D are independent given A, C\nB and D are independent given C, E\nB and E are independent given A, C\nB and E are independent given A, D\nB and E are independent given C, D\nC and E are independent given A, D\nB and E are independent given B, D",
  "ind. 3": "A and D are independent given B, C, E\nB and D are independent given B, C, D\nB and D are independent given A, C, E\nB and E are independent given A, C, D\nB and D are independent given A, B, D"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with E. B correlates with C. B correlates with D. C correlates with D. C correlates with E. However, A is independent of B. A and B are independent given D. A and B are independent given D and E. A and B are independent given E. A is independent of D. A and D are independent given B. A and D are independent given B and C. A and D are independent given B, C and E. A and D are independent given B and E. A and D are independent given E. B is independent of E. B and E are independent given A. B and E are independent given A and C. B and E are independent given A, C and D. B and E are independent given A and D. B and E are independent given D. C and D are independent given A and B. C and D are independent given A, B and E. C and D are independent given B. C and D are independent given B and E. C and E are independent given A. C and E are independent given A and B. C and E are independent given A, B and D. C and E are independent given A and D. D is independent of E. D and E are independent given A. D and E are independent given A and B. D and E are independent given A, B and C. D and E are independent given A and C. D and E are independent given B. D and E are independent given B and C.", "Hypothesis": "D influences C through some mediators.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of E\nB is not independent of C\nB is not independent of D\nC is not independent of D\nC is not independent of E\nA is independent of B\nA is independent of D\nB is independent of E\nD is independent of E",
  "ind. 1": "A and B are independent given D\nA and B are independent given E\nA and D are independent given B\nA and D are independent given E\nB and E are independent given A\nB and E are independent given D\nC and D are independent given B\nC and E are independent given A\nD and E are independent given A\nD and E are independent given B",
  "ind. 2": "A and B are independent given D, E\nA and D are independent given B, C\nA and D are independent given B, E\nB and E are independent given A, C\nB and E are independent given A, D\nC and D are independent given A, B\nC and D are independent given B, E\nC and E are independent given A, B\nC and E are independent given A, D\nD and E are independent given A, B\nD and E are independent given A, C\nD and E are independent given B, C",
  "ind. 3": "A and D are independent given B, C, E\nB and E are independent given A, C, D\nC and D are independent given A, B, E\nB and D are independent given A, B, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. A and B are independent given C. B is independent of C. B and C are independent given A. C and E are independent given A, B and D.", "Hypothesis": "D directly affects E.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B\nB is independent of C",
  "ind. 1": "A and B are independent given C\nB and C are independent given A",
  "ind. 3": "B and D are independent given A, B, D"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with B. A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A and D are independent given B and C. B and E are independent given A, C and D. B and E are independent given A and D. C and E are independent given A, B and D. C and E are independent given A and D.", "Hypothesis": "B influences C through some mediators.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E",
  "ind. 2": "A and D are independent given B, C\nB and E are independent given A, D\nC and E are independent given A, D",
  "ind. 3": "B and E are independent given A, C, D\nB and D are independent given A, B, D"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with B. A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A and D are independent given B and C. B and E are independent given A, C and D. B and E are independent given A and D. C and E are independent given A, B and D. C and E are independent given A and D.", "Hypothesis": "E influences B through some mediators.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E",
  "ind. 2": "A and D are independent given B, C\nB and E are independent given A, D\nC and E are independent given A, D",
  "ind. 3": "B and E are independent given A, C, D\nB and D are independent given A, B, D"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with B. A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A and D are independent given B and C. B and E are independent given A, C and D. B and E are independent given A and D. C and E are independent given A, B and D. C and E are independent given A and D.", "Hypothesis": "C influences E through some mediators.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of B\nA is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E",
  "ind. 2": "A and D are independent given B, C\nB and E are independent given A, D\nC and E are independent given A, D",
  "ind. 3": "B and E are independent given A, C, D\nB and D are independent given A, B, D"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. B and D are independent given A and C. B and D are independent given A, C and E. B and E are independent given A and C. B and E are independent given A, C and D. D and E are independent given A, B and C. D and E are independent given A and C.", "Hypothesis": "A directly affects C.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 2": "B and D are independent given A, C\nB and E are independent given A, C\nD and E are independent given A, C",
  "ind. 3": "B and D are independent given A, C, E\nB and E are independent given A, C, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. B and D are independent given A and C. B and D are independent given A, C and E. B and E are independent given A and C. B and E are independent given A, C and D. D and E are independent given A, B and C. D and E are independent given A and C.", "Hypothesis": "A directly affects D.",
  "label": 1,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 2": "B and D are independent given A, C\nB and E are independent given A, C\nD and E are independent given A, C",
  "ind. 3": "B and D are independent given A, C, E\nB and E are independent given A, C, D\nD and E are independent given A, B, C"
 },
 {
  "input": "Premise: Suppose there is a closed system of 5 variables, A, B, C, D and E. All the statistical relations among these 5 variables are as follows: A correlates with C. A correlates with D. A correlates with E. B correlates with C. B correlates with D. B correlates with E. C correlates with D. C correlates with E. D correlates with E. However, A is independent of B. B and D are independent given A and C. B and D are independent given A, C and E. B and E are independent given A and C. B and E are independent given A, C and D. D and E are independent given A, B and C. D and E are independent given A and C.", "Hypothesis": "E directly affects D.",
  "label": 0,
  "R.V.s": "5\nA\nB\nC\nD\nE",
  "ind. 0": "A is not independent of C\nA is not independent of D\nA is not independent of E\nB is not independent of C\nB is not independent of D\nB is not independent of E\nC is not independent of D\nC is not independent of E\nD is not independent of E\nA is independent of B",
  "ind. 2": "B and D are independent given A, C\nB and E are independent given A, C\nD and E are independent given A, C",
  "ind. 3": "B and D are independent given A, C, E\nB and E are independent given A, C, D\nD and E are independent given A, B, C"
 }
]

# %%
prompts=[
    """Please give me the number of random variables in given premise in JSON format {"number_of_random_variables": }.
Please just give me the desired output and don't explain anymore.""",
"""Please give me the names of all random variables with arrangement in given premise in JSON format {"names_of_random_variables": }.
Please just give me the desired output and don't explain anymore.""",
"""If 2 random variables, for instance R_1 and R_2, are not independent, write it in this form: "R_1 is not independent of R_2".
If 2 random variables, for instance R_1 and R_2, are independent, write it in this form: "R_1 is independent of R_2".
If there exist 2 random variables, for instance R_1 and R_2, are conditionally independent given a third random variable, for instance R_3,  write it in this form: "R_1 and R_2 are independent given R_3".
Please give me all the dependencies, conditional and unconditional indepencies between all random variables in JSON format in exactly the following shape:
{
  "All_of_Statistical_Relations":
  {
  "Dependencies": [["R_1 is not independent of R_2"], [...], ...],
  "Unconditional Independencies": [["R_1 is independent of R_2"], , ...],
  "Conditional Independencies": [[ "R_1 is independent of R_2 given R_3, ...], ...]
  }
}.
Please just give me the desired output and don't explain anymore.""",
"""I am implementing an algorithm that utilizes a set of random variables. In the initial phase, each random variable is treated as a node within a fully connected undirected graph.
Based on the order of random variables provided in a JSON format, please construct the adjacency matrix for this graph. Ensure that each row and column of the matrix is labeled with the name of the corresponding random variable.
For example for 2 random variables  M, N, we have:
{
  "M": {"M": 0, "N": 1},
  "N": {"M": 1, "N": 0}
}
Only the adjacency matrix is required, with no need for discussion on any other types of dependencies or independencies.""",
"""Task: Update the adjacency matrix based on the specified unconditional independencies between random variables. Each pair of variables that is declared independent should have their corresponding value set to zero in the adjacency matrix. The initial adjacency matrix and the list of independencies are provided below. Please ensure all independencies are correctly reflected in the updated matrix.
Instruction = Instructions:
- For each pair of variables listed as independent, set their corresponding entries in the adjacency matrix to 0.
- Do not change any other entries except those specified by the independencies.
- Provide the updated adjacency matrix in JSON format.\n
Output_requirement = Output Requirement:
Please provide the updated adjacency matrix in JSON format ensuring all specified independencies are accurately reflected.""",
"""Task: Update the adjacency matrix based on the specified conditional independencies between random variables. Each pair of variables that is declared independent should have their corresponding value set to zero in the adjacency matrix. The initial adjacency matrix and the list of independencies are provided below. Please ensure all independencies are correctly reflected in the updated matrix.

Instruction = Instructions:
- For each pair of variables listed as independent given other variable(s), set their corresponding entries in the adjacency matrix to 0.
- Do not change any other entries except those specified by the independencies.
- Provide the updated adjacency matrix in JSON format.

Output_requirement = Output Requirement:
Please provide the updated adjacency matrix in JSON format ensuring all specified independencies are accurately reflected.
Please just show updated adjacency matrix in output.
""",
"""Task: Given an initial adjacency matrix represented in JSON format, your goal is to identify all pairs of columns in each row that have value "1". Follow these steps:

Step 1: Identify all rows (key values) in the matrix where there are two or more than two columns with value "1" in them. For each identified row, find all pairs of different columns where the values are "1".
Step 2: Display these pairs in a simplified JSON format where each row name is a key, and the value is a list of column names that are identified in step 1.
step 3: Only row with at least two columns with "1" value must be in the output.

Input Format: The initial adjacency matrix will be provided as a JSON object.

Output Format: The output should be a JSON object containing pairs of columns for each row that meets the criteria specified in Step 1. If no pairs are found for a particular row, exclude it from the output.
Ensure to exclude rows that do not contain any pairs from the results. don't use any programming tool.
""",
"""Given the 'All Pairs' JSON and the list of independencies, follow these instructions step by step:

Instruction: For each key in 'All Pairs', delete all the pairs that are not mentioned as independent in the "independencies" list and return other with all their values.

The 'All Pairs' JSON contains pairs of elements associated with each key. The goal is to update this JSON by removing pairs that are not mentioned as independent.

The list of independencies provides information about which pairs are independent of each other.

just return 'All Pairs' JSON accordingly
""",
"""
Given the initial adjacency matrix represented as a JSON object and the 'All Pairs' list, for each key-value pair ('R') in 'All Pairs', modify the initial adjacency matrix as follows:

1- Set the value in the 'C1' row and 'R' column to 0: ('C1', 'R') = 0.
2- Set the value in the 'C2' row and 'R' column to 0: ('C2', 'R') = 0.
Ensure that only the specified modifications are made, and all other entries in the adjacency matrix remain unchanged.

Ensure that only the specified modifications are made, and all other entries in the adjacency matrix remain unchanged.
After making these changes, provide the updated adjacency matrix. Don’t explain anything more.
""",
"""
Instructions:
To extract and understand causal relations in the adjacency matrix:
For each specified variable "R" and "C", for instance, that are listed in the adjacency matrix:
  - If matrix entry at ["R", "C"] = 1 and ["C", "R"] = 1, then the causal direction between "R" and "C" is undetermined.
  - If matrix entry at ["R", "C"] = 1 and ["C", "R"] = 0, then "R" is a direct cause of "C" or "C" is a direct effect of "R".
  - If matrix entry at ["R", "C"] = 0 and ["C", "R"] = 1, then "C" is a direct cause of "R" or "R" is a direct effect of "C".

Evaluate the hypothesis based on the given partially directed acyclic graph presented as an adjacency matrix with the given Instruction


Please provide a rigorous evaluation, examining how the hypothesis aligns with the graph's structure and any potential implications or contradictions.

The answer format should be exactly as follows:
answer_format =
Please assess this hypothesis and provide your answer in the following JSON format:
{
  "Choice_of_Answers":
  {"Yes.", "No."}
}."""

]

# %%
prompts=[
"""1- The number of random variables in given premise in JSON format:""",
"""2- The names of all random variables with arrangement in given premise :""",
"""3- All the dependencies, conditional and unconditional indepencies between all random variables:""",
"""4- The adjacency matrix of all random variables where each random variable is treated as a node within a fully connected undirected graph:""",
"""5- Update the adjacency matrix based on the specified unconditional independencies between random variables. Each pair of variables that is declared independent should have their corresponding value set to zero in the adjacency matrix. 
- For each pair of variables listed as independent, we set their corresponding entries in the adjacency matrix to 0.
- We do not change any other entries except those specified by the independencies.""",
"""6- Update the adjacency matrix based on the specified conditional independencies between random variables. Each pair of variables that is declared independent should have their corresponding value set to zero in the adjacency matrix.
- For each pair of variables listed as independent given other variable(s), we set their corresponding entries in the adjacency matrix to 0.
- We do not change any other entries except those specified by the independencies.""",
"""7- Identify all pairs of columns in each row that have value "1" by following these steps:
Step 1: Identify all rows (key values) in the matrix where there are two or more than two columns with value "1" in them. For each identified row, find all pairs of different columns where the values are "1".
Step 2: Display these pairs in a simplified JSON format where each row name is a key, and the value is a list of column names that are identified in step 1.
step 3: Only row with at least two columns with "1" value must be in the output.""",
"""8- For each key in 'All Pairs', we delete all the pairs that are not mentioned as independent in the "independencies" list and return other with all their values:""",
"""9- Given the updated adjacency matrix represented and the 'All Pairs' list, for each key-value pair ('R') in 'All Pairs', we modify the adjacency matrix as follows:
1- We set the value in the 'C1' row and 'R' column to 0: ('C1', 'R') = 0.
2- We set the value in the 'C2' row and 'R' column to 0: ('C2', 'R') = 0.""",
"""10- For each specified variable "R" and "C", for instance, that are listed in the adjacency matrix:
  - If matrix entry at ["R", "C"] = 1 and ["C", "R"] = 1, then the causal direction between "R" and "C" is undetermined.
  - If matrix entry at ["R", "C"] = 1 and ["C", "R"] = 0, then "R" is a direct cause of "C" or "C" is a direct effect of "R".
  - If matrix entry at ["R", "C"] = 0 and ["C", "R"] = 1, then "C" is a direct cause of "R" or "R" is a direct effect of "C".
We rigorously evaluate the hypothesis based on the given partially directed acyclic graph presented as an adjacency matrix and provide the final Yes/No:"""
]

# %%
prompt=[]
prompt.append("I want you to use PC algorithm to evaluate a Hypothesis given a premise. Here, I provide example(s) with step-by-step instruction, and your job is to follow the same steps for the user provided premise and Hypothesis. Example(s)")
for id in [0,1,2,3,4,5,6,7,19,20,21,22,23,24,25,26,39,40,41,42,43,44,45,46]:
    steps=x=[info[i+id] for i in [0,60,120,180,240,300,360,420,480,540] ]
    input=inputs[id]
    prompt.append(str(input["input"]))
    prompt.append("Hypothesis:"+input["Hypothesis"])
    for k in range(10):
        prompt.append(str(prompts[k]))
        #prompt.append(str(steps[k][list(steps[k].keys())[0]]))
        prompt.append(str(steps[k]))
        
    prompt.append("_________________________________________________________________")
prompt.append("Here is the user premise and Hypothesis:")
prompt='\n'.join(prompt)


# %%
output={}
for test_id in [8,9,10,11,12,13,14,15,16,17,18,27,28,29,30,31,32,33,34,35,36,37,38,47,48,49,50,51,52,53,54,55,56,57,58,59]:
    user_query="\n".join([inputs[test_id]["input"],"Hypothesis:"+inputs[test_id]["Hypothesis"]])
    True_answer=inputs[test_id]["label"]
    print(f"Case: {test_id}")
    print(user_query)
    output[test_id]=llm(user_query, prompt)
    print(output[test_id])
    print(True_answer)
    print("**********************************************")



