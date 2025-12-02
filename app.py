import gradio as gr
print(gr.__version__)
# Define a function use binary search to process step by step
# Parameters: arr_string (input array in string format), target_string (input target value in string format)
def binary_search_step_by_step(arr_string,target_string):
    step = []
    try:    # Change the input array(string) into integer
        arr = list(map(int,arr_string.strip().split(",")))
        if arr != sorted(arr):      # Make the array into sorted array if it is unsorted
            arr.sort()
            step.append(f"The input array is unordered, and has been sorted as: {arr}")  
    except ValueError:     # Give the incorrect hint and return the input array is not correct
        return "The input array is not correct. Please enter only numbers with commas seperated (e.g.: 1,2,3,4,5)."
    try:   # Change the target into integer
        target = int(target_string.strip())
    except ValueError:     # Give the incorrect hint and return if the input target is not integer
        return "The input target is not correct. Please enter integer (e.g.: 2)."

    left = 0              # Set up the base case for binary search
    right = len(arr)-1         
    step.append(f"the original searching range: arr = {arr}, target = {target}, left = {left}, right = {right}")    # Record the initial search range

    while left <= right:         # Continue searching while left boundary is less than or equal to right boundary (core loop of binary search)
        mid = (left+right) // 2  # Calculate the middle index
        step.append(f"record left and right,the position and value of mid: left = {left}, right = {right}, mid = {mid}, mid_value = {arr[mid]}")  # Record current left/right boundaries, middle index, and value at middle index
        if arr[mid] == target:   # Target found
            step.append(f"find the target: target {target} is at the position of {mid}")
            return "\n".join(step) # Return result (join step list with newlines)
        elif arr[mid] < target:  # Target is greater, change left
            step.append(f"target {target} > {arr[mid]}, narrow the left boundary: left =  {mid + 1}")
            left = mid + 1
        else:                    # Target is smaller, change right
            step.append(f"target {target} < {arr[mid]}, narrow the right boundary: right =  {mid - 1}")
            right = mid - 1
    step.append(f"target:{target} does not find")  # The target is not in the array
    return "\n".join(step)

## Create a visualization interface with Gradio (Title: Binary Search Visualization Tool)
with gr.Blocks(title="Binary search visualization tool") as demo: 
    gr.Markdown("Enter a list of numbers (sorted or unsorted) using commas to separate and a target value.") # Prompt user for input format

    arr_input = gr.Textbox(label="Enter a array (e.g., 1,3,5,7,9)",
                           placeholder="Please enter integers separated by commas") # Array input box: show example (e.g., 1,3,5,7,9)
    target_input = gr.Textbox(label="Enter target value (e.g., 7)", placeholder="Please enter a single integer")  # Target value input box: prompt to enter a single integer

    output_box = gr.Textbox(label="Search Steps", lines=10) # Output box: display search steps (set height to 10 lines)

    submit_button = gr.Button("Start Searching") # Submit button: trigger binary_search_step_by_step function when clicked
    submit_button.click(binary_search_step_by_step, inputs=[arr_input, target_input], outputs=output_box) # pass input box contents as parameters, and output result to output box

if __name__ == "__main__": # Launch the Gradio interface
    demo.launch()






