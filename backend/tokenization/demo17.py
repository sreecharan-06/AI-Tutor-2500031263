# input/output token budget and API Cost Calculation


def read_number(prompt, default, parse=int):
    """Read a number from input, falling back to default on blank input."""
    raw = input(prompt).strip()
    return parse(raw) if raw else default


system_tokens = read_number("\nEnter system prompt tokens: ", 350)
query_tokens = read_number("Enter user query tokens: ", 150)
number_of_chunks = read_number("Enter number of retrieved chunks: ", 3)
tokens_per_chunk = read_number("Enter average tokens per chunk: ", 250)
retrieved_tokens = number_of_chunks * tokens_per_chunk
history_tokens = read_number("Enter previous chat history tokens: ", 1800)
output_tokens = read_number("Enter expected output tokens per request: ", 420)
requests_per_day = read_number("Enter number of requests per day: ", 6000)
 
input_tokens = (system_tokens+ query_tokens+ retrieved_tokens+ history_tokens)
 
total_tokens_per_request = input_tokens + output_tokens
 
daily_input_tokens = input_tokens * requests_per_day
 
daily_output_tokens = output_tokens * requests_per_day
 
daily_total_tokens = daily_input_tokens + daily_output_tokens
 
monthly_total_tokens = daily_total_tokens * 30
 
input_price = read_number("\nEnter input price per million tokens: ", 0.40, float)
 
output_price = read_number("Enter output price per million tokens: ", 2.00, float)
 
input_cost = (input_tokens / 1000000) * input_price
 
output_cost = (output_tokens / 1000000) * output_price
 
cost_per_request = input_cost + output_cost
 
daily_cost = cost_per_request * requests_per_day
 
monthly_cost = daily_cost * 30
 
yearly_cost = monthly_cost * 12
 
print("\n----- TOKEN CONSUMPTION PER REQUEST -----")
print("System Prompt Tokens:", system_tokens)
print("User Query Tokens:", query_tokens)
print("Retrieved Chunk Tokens:", retrieved_tokens)
print("Previous Chat History Tokens:", history_tokens)
print("Total Input Tokens:", input_tokens)
print("Expected Output Tokens:", output_tokens)
print("Total Tokens Per Request:", total_tokens_per_request)
 
print("\n----- DAILY TOKEN CONSUMPTION -----")
print("Daily Input Tokens:", daily_input_tokens)
print("Daily Output Tokens:", daily_output_tokens)
print("Daily Total Tokens:", daily_total_tokens)
 
print("\nMonthly Total Tokens:", monthly_total_tokens)
 
print("\n----- API COST ESTIMATION -----")
print("Cost Per Request:", cost_per_request)
print("Daily API Cost:", daily_cost)
print("Monthly API Cost:", monthly_cost)
print("Yearly API Cost:", yearly_cost)