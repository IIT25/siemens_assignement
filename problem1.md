# Problem 1

Imagine a working process where loads are provided by the Loads department in the form of Excel files. Design engineers create a mechanical design. Then, the Structural Analysis engineer makes a selection of the most critical loads and builds an FEA model from the given geometry, where these loads are applied. Simplifications will need to be made in order to keep the model small. Once completed, the model is run on a linux cluster. When the run is completed, results are retrieved and imported into the model. Then the engineer needs to check the results for each selected load case. A report will be created and feedback provided to the Design department about observed effects and potential improvements.

## Which part of the process would you try to automate first?
Multiple parts of this workflow could be automated. My first thought was to try to start with the part where the engineer has to check the results for each of the selected load cases and create a report based on the previous step, as this could make the iterative improvements of the mechanical design quicker. For this I would first gather information on  the format of the expected results, as well as the rules by which they are evaluated. After this I would sequentially implement the below defined steps, while making sure that my code is properly tested in all of the phases. I decided to include some LLM calls to be more expressive in the report, but if we want more deterministic reporting they could be omitted and the final report generation can be made with a predefined set of potential outcomes for example. A consideration I would take when including them is that I would always indicate the results in some format beside the generated report.

## What are the steps in the automation of the task you have chosen?
Repeated for each load case. 
- Reading of the results for the certain load case.
- Selecting relevant results and/or calculating additional metrics based on the results.  

After all the cases have been processed
- Evaluating the gathered values.
- Generating the report.

## Which functions would you define?
`load_result()`: Loads the results retrieved from the run on the linux cluster in a raw form. It checks for errors encountered during the run and the basic validity of the results, and formats them for easier processing in the upcoming steps. 
If the results were retrieved in some serialized format, in a file for example, it can take a path to the file as an input and use that to access the data. If that is not the case we can use an API call to retrieve them.
If an error code has been encountered it calls `error_call_llm()`, and throws an error with the explanation as the message. It will be handled and returned as the final output in place of the report. 

`error_call_llm()`: Makes a call to an LLM finetuned on the documentations, to get an explanation of the error message.

`aggregate_result(result)`: Based on the structure of our results, this function could for example select values from the results that lie outside the normal range, or ones that are deemed relevant by any other criteria. It could also calculate additional metrics from the results that is deemed relevant.

`evaluate_results(results_list)`: After all the results of all the loads have been aggregated, this function evaluates the overall performance, based on the selected relevant informations from each case.

`assemble_report(collected_data,)`: Creates the report with the evaluated data and additional metrics, with given format specifiers.


## What are the advantages and disadvantages of your approach?
The main advantage of this approach is that it systematically evaluates the results, and makes this part of the process faster and more reliable as it eliminates some potential for human error.

The main disadvantage of this is that while it automates most of the engineer's work after the run is completed it still requires some human contribution for the feedback to the Design department, specifying the potential improvements, as this would be difficult to accurately predict.

## How will you make sure your code is robust?
By validating the incoming data, in this case the results.  
I would also include unit tests for the functions, as well as tests to ensure the validity of the final process, even for edge-cases.