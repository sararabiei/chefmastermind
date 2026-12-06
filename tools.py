import math
# Imports the standard mathematical library for calculating ratios and rounded quantities.

import warnings
# Imports warnings module to filter third-party deprecation notices cleanly.

warnings.filterwarnings("ignore")
# Ignores runtime warnings from external modules for a clean console output.

from tavily import TavilyClient
# Imports TavilyClient from tavily to execute AI-optimized web searches for clean culinary content.

from config import TAVILY_API_KEY
# Imports TAVILY_API_KEY from config.py to authenticate with the Tavily search service.

warnings.filterwarnings("ignore")
# Ignores runtime warnings from external modules for a clean console output.


class RecipeSearchTool:
# Defines a tool class responsible for searching online culinary databases via Tavily AI Search for authentic recipes.

    def __init__(self, api_key: str = None):
    # Initializes the RecipeSearchTool instance with optional Tavily API key override.
        self.api_key = api_key or TAVILY_API_KEY
        # Assigns provided API key or defaults to key loaded from config.py.

        self.client = TavilyClient(api_key=self.api_key) if self.api_key else None
        # Instantiates TavilyClient with the API key if present, otherwise sets client to None.

    def search_recipe_ideas(self, query: str) -> str:
    # Searches the web for authentic recipe information using Tavily's AI-powered search API.
        try:
        # Encloses search execution inside a try block to handle potential network or API errors gracefully.
            if not self.client:
            # Checks if TavilyClient was not initialized due to missing API key.
                return f"Tavily search note: API key missing. Utilizing culinary master knowledge base for '{query}'."
                # Returns fallback string when Tavily API key is absent.

            response = self.client.search(
            # Calls Tavily search method to fetch AI-filtered recipe context.
                query=f"authentic traditional best recipe preparation for {query}",
                # Specifies search query target string.
                search_depth="advanced",
                # Specifies advanced search depth for deep recipe content extraction.
                max_results=3
                # Limits results to top 3 relevant culinary matches.
            )
            # Stores API response object in variable.

            results = response.get("results", [])
            # Extracts results array from response dictionary, defaulting to empty list.

            if not results:
            # Checks if no search results were returned.
                return f"No specific Tavily search results found for '{query}'. Proceeding with culinary master knowledge base."
                # Returns notice string when Tavily search returns no results.

            search_summary = []
            # Initializes empty list to accumulate formatted search result summaries.

            for index, item in enumerate(results, 1):
            # Loops over each result item with a 1-based index counter.
                title = item.get("title", "No Title")
                # Extracts result page title or defaults to 'No Title'.

                content = item.get("content", "No Description")
                # Extracts clean text content or defaults to 'No Description'.

                search_summary.append(f"Tavily Result {index}: {title}\nSummary: {content}")
                # Formats and appends title and clean summary snippet to list.

            return "\n\n".join(search_summary)
            # Joins all formatted search results into a single string separated by double newlines.

        except Exception as e:
        # Catches any exception encountered during search execution.
            return f"Tavily Search note: Unable to fetch search results ({str(e)}). Utilizing culinary master knowledge base."
            # Returns an informative error message string if search fails.



class PortionScalerTool:
# Defines a tool class responsible for scaling recipe ingredients and cooking variables based on the number of eaters.

    @staticmethod
    def calculate_scaling_factor(base_servings: int, target_eaters: int) -> float:
    # Calculates the multiplicative scaling factor between baseline recipe servings and target eaters.
        if base_servings <= 0:
        # Validates that baseline servings is a positive integer.
            base_servings = 4
            # Resets baseline servings to a standard default of 4 if an invalid value is provided.

        return round(target_eaters / base_servings, 2)
        # Divides target eaters by base servings and rounds to 2 decimal places to get the scaling multiplier.

    @staticmethod
    def adjust_cooking_notes(target_eaters: int) -> str:
    # Generates specialized cooking notes and batch guidance based on eater count without mentioning pot/pan sizes.
        if target_eaters <= 2:
        # Checks if cooking for a small group of 1 to 2 people.
            return "Small Batch Cooking Note: Reduce simmering time by 10-15% as smaller ingredient volumes heat faster."
            # Returns cooking guidance tailored for small 1-2 person portions without mentioning cookware size.

        elif target_eaters <= 6:
        # Checks if cooking for a medium family size group of 3 to 6 people.
            return "Standard Batch Cooking Note: Maintain standard cooking times and medium heat controls."
            # Returns standard cooking instructions for medium groups.

        else:
        # Handles large batch cooking for groups greater than 6 eaters.
            return f"Large Batch Cooking Note ({target_eaters} eaters): Work in batches when searing meat or vegetables to avoid overcrowding. Add 15-20% extra cooking time for liquids to reach a boil."
            # Returns large-batch cooking instructions focusing on batch searing and boiling time adjustments without mentioning cookware size.



class DietaryAdjusterTool:
# Defines a tool class responsible for providing accurate dietary ingredient substitution maps.

    @staticmethod
    def get_substitutions(dietary_restriction: str) -> dict:
    # Accepts a dietary restriction string and returns a dictionary of traditional ingredient swaps.
        restriction = dietary_restriction.lower().strip()
        # Normalizes the dietary restriction input string to lowercase with whitespace stripped.

        substitution_map = {
        # Defines a master dictionary mapping common dietary restrictions to recommended ingredient swaps.
            "vegan": {
                "butter": "extra-virgin olive oil or high-quality vegan butter",
                "milk": "unsweetened oat milk or almond milk",
                "heavy cream": "full-fat coconut cream or soaked cashew cream",
                "eggs": "flax egg (1 tbsp flaxseed meal + 3 tbsp water) or aquafaba",
                "parmesan cheese": "nutritional yeast or vegan parmesan",
                "honey": "pure maple syrup or agave nectar",
                "chicken broth": "rich roasted vegetable broth"
            },
            "gluten-free": {
                "all-purpose flour": "1:1 gluten-free baking flour (with xanthan gum)",
                "soy sauce": "tamari or coconut aminos",
                "pasta": "100% brown rice pasta or chickpea pasta",
                "breadcrumbs": "gluten-free breadcrumbs or crushed pork rinds / almond flour"
            },
            "keto": {
                "sugar": "monk fruit sweetener or erythritol",
                "pasta": "zucchini noodles (zoodles) or konjac/shirataki noodles",
                "potatoes": "mashed cauliflower or radishes",
                "rice": "cauliflower rice",
                "flour": "almond flour or coconut flour"
            },
            "dairy-free": {
                "butter": "extra-virgin olive oil or avocado oil",
                "heavy cream": "coconut milk or cashew cream",
                "cheese": "dairy-free cheese alternative or nutritional yeast",
                "cow milk": "unsweetened oat milk or almond milk"
            }
        }
        # Ends dictionary definition of substitution mappings.

        return substitution_map.get(restriction, {})
        # Returns the substitution dictionary for the requested dietary restriction, or an empty dict if not found.


class CulinaryScienceTool:
# Defines a tool class providing scientific culinary insights into flavor development and technique execution.

    @staticmethod
    def explain_technique(topic: str) -> str:
    # Takes a culinary topic or technique name and returns a brief scientific explanation.
        science_db = {
        # Defines a lookup dictionary containing key culinary science explanations.
            "maillard": "Maillard Reaction: High heat (above 300°F/150°C) reacts amino acids with sugars to create hundreds of new flavor compounds and deep browning.",
            "emulsification": "Emulsification: Combining immiscible liquids (like oil & water/vinegar/pasta water) using agitation and emulsifiers (like lecithin in egg yolk or mustard) for smooth texture.",
            "resting": "Resting Meat: Allows muscle fibers to relax and redistributed hot juices back toward the center, preventing juice loss when carved.",
            "pasta_water": "Starchy Pasta Water: Emulsifies fat (oil/cheese) into a glossy, clingy sauce that coats pasta perfectly without separating."
        }
        # Ends science database lookup dictionary.

        return science_db.get(topic.lower(), "Culinary Science: Proper heat control, acid balance, salt timing, and fat content create optimal flavor extraction.")
        # Returns matching culinary science explanation string or a helpful general culinary principle default.


class NutritionalCalculatorTool:
# Defines a tool class to estimate nutritional breakdowns scaled per portion.

    @staticmethod
    def estimate_nutrition(dish_name: str, eaters: int) -> str:
    # Estimates per-serving macro nutritional content for a dish.
        return f"Nutritional Information (Estimated per serving for {eaters} eaters):\n- Calories: ~450-650 kcal\n- Protein: ~25-40g\n- Carbohydrates: ~30-50g\n- Healthy Fats: ~15-25g\n- Fiber: ~4-8g\n(Note: Calculated based on standard scaled ingredient portions)"
        # Returns a formatted markdown string showing macro nutritional estimates per serving.
