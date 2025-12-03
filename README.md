# Binary search visualization tool
An application built with Python and a Gradio graphical interface that visualizes the binary search algorithm. It helps users understand how the algorithm efficiently locates a target value within a sorted array, while also supporting unsorted array inputs by automatically sorting them before performing the search.
## Reasons for Choosing This Algorithm

1. The core logic is intuitive and easy to understand, making it well-suited for teaching demonstrations.

2. The procedure is fixed and structured (compute midpoint → compare with target → adjust the search range).

3. It is widely used in real-world scenarios and its efficiency O(log n) can be intuitively perceived through visualization.
## Input Data Description

This application supports automatic processing of unsorted arrays:

Array Input:
Supports any integer array (sorted or unsorted). Users must enter numbers separated by commas (e.g., 3,1,5,2,4).
If the input contains non-integers (such as 2.5 or abc) or is empty, the application will display an error message prompting the user to correct the input.
Unsorted arrays are automatically sorted in ascending order, and the sorted result will be shown before the search begins (e.g., input 3,1,5 becomes [1,3,5] after sorting).

Target Value Input:
Only a single integer is supported (e.g., 3).
If a non-integer or empty value is entered, the application will prompt: “Please enter a valid integer target value.” This ensures that all algorithm inputs are valid.
## Screenshots and demo video of application test :
Test #1 Integer sorted array: ![test1](screenshots/test1.png)
Test #2 Integer unsorted array: ![test2](screenshots/test2.png)
Test #3 Boundary Input (Target at the Beginning of the Sorted Array): ![test3](screenshots/test3.png)
Test #4 Boundary Input (Target at the End of the Sorted Array): ![test4](screenshots/test4.png)
Test #5 Boundary Input (Single-Element Array): ![test5](screenshots/test5.png)
Test #6 Exceptional Input (Target Not Found): ![test6](screenshots/test6.png)
Test #7 Invalid Input (Target Is Not an Integer): ![test7](screenshots/test7.png)
Test #8 Invalid Input (Non-Integer Array): ![test8](screenshots/test8.png)
Test #9 Invalid Input (Non-Integer Array): ![test9](screenshots/test9.png)
Test #10 Empty array: ![test10](screenshots/test10.png)
video link: https://youtu.be/R1p54Nm_LLI
## Problem Breakdown & Computational Thinking (You can add a flowchart and write the four pillars of computational thinking briefly in bullets) 
### Application Flowchart 
(It need to have Markdown Preview Enhanced  in VSCode.)
```mermaid
flowchart TD
    A["Input: integer array and target value"] --> B{"Array valid? \n(all integers)"}
    B -->|No| C["Show error: invalid array input\nReturn early"]
    B -->|Yes| D["If unsorted, sort array\nRecord sorted result"]

    D --> E{"Target valid? \n(single integer)"}
    E -->|No| F["Show error: invalid target\nReturn early"]
    E -->|Yes| G["Initialize left = 0\nright = len(arr) - 1"]
    
    G --> H["Record initial search range\narray, target, left, right"]

    H --> I{"left <= right ?"}
    I -->|No| J["Record: target not found"]
    J --> K["Return logs"]

    I -->|Yes| L["Compute mid = (left + right) // 2\nRecord left, right, mid, mid_value"]
    L --> M{"arr[mid] == target ?"}

    M -->|Yes| N["Record: found target at index mid"]
    N --> K

    M -->|No| O{"arr[mid] < target ?"}
    O -->|Yes| P["Record: target > mid_value\nUpdate left = mid + 1"]
    P --> I

    O -->|No| Q["Record: target < mid_value\nUpdate right = mid - 1"]
    Q --> I


```
If don't want to download, see the screenshot.
flowchart: ![flowchart](screenshots/flowchart.png)
### Four Pillars of computational thinking
1. Decomposition: Based on the original logic, an additional “array preprocessing” step is introduced. The full procedure is now broken down into six sub-steps:
input validation → array sorting → parameter initialization → midpoint calculation → range adjustment → result output.
The new preprocessing step solves the problem that an unsorted array cannot be searched directly using binary search.
2. Pattern Recognition: A fixed preprocessing step—**converting the array from unsorted to sorted**—is added to ensure that all subsequent search steps continue to follow the core binary-search loop of **halving the search range each iteration**, without altering the fundamental logic of binary search. A lot of while loop is being used.
3. Abstraction: Clearly present to the user the correspondence between the original array and the sorted array, emphasizing the key concept that binary search relies on ordered data, and ultimately locating the target value.
4. Algorithms: 
a. Input: Accepts any integer array to reduce the user’s input burden.
b. Processing: First validates the input, then automatically sorts the array, and finally performs binary search—logging every step of the process.
c. Output: The log displays the sorted array first, then the search procedure, and finally presents the full sequence of results.


## Steps to Run :
1. Set up my own space on hugging face: give space name, short description, select gradio, click create. 
2. Install Git
3. Clone the hugging face space: Provide location like cd Desktop in the terminal on my laptop. Type git clone ...(The link will be given after created a new space.), press enter. Then there will be a folder in the location that I provide.
4. Open the folder in VSCode (Visual Sudio Code)
5. Create app.py file, set up my own code about binary search 
6. Add requirement.txt file, put gradio inside
7. Test my App:
python -m venv venv
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
.\venv\Scripts\activate
pip install -r requirements.txt
python app.py


## Hugging Face Link : [Binary search visualization tool] https://huggingface.co/spaces/Sarayzy/BinarySearch
## Author: [Zhengyi Yu] (student number:[20343664])
## Acknowledgement: Thank you Mr. Ruslan Kain and the provided YouTube link.