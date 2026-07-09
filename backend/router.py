from backend.llm import select_function,explain_results
from backend.tools import FUNCTIONS


class QueryRouter:

    def route_query(self, query: str):
        result = select_function(query)
        function_name = result["function"]
        arguments = result["arguments"]
        
        func = FUNCTIONS.get(function_name)

        if func is None:
            return {
                "error": f"Unknown function: {function_name}"
            }

        
        results = func(**arguments)
        return {
            "query": query,
            "function": function_name,
            "arguments": arguments,
            "results": results,
            "explanation": explain_results(query, results)
        }
        
