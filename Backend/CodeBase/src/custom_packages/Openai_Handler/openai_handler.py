"""
    openai_api_handler Module

    Author: Shohrab Hossain

    Description:
    ------------
        The `openai_api_handler` module provides utility functions for interacting with the OpenAI API 
        to generate structured reports and extract relevant details from construction project data. 
        It is designed to assist in producing professional early cost prediction reports for building 
        construction projects using AI-generated insights.

    Functions:
    ----------
        - generate_response(input_data: dict, prediction: dict) -> dict:
            Generates a structured early cost prediction report in JSON format based on project details 
            and a given cost prediction.

        - extract_info(input_data: dict) -> dict:
            Extracts key project details (such as type of work, main construction elements, 
            floor area, storeys, location, and date) from structured input data and formats them 
            into a JSON structure.

        - generate_title_projectDetails(input_data: dict) -> dict:
            Creates a structured JSON response containing a title and a project details section 
            based on the given construction data.

        - generate_costAnalysis(input_data: dict, prediction: dict) -> dict:
            Performs an extensive cost analysis based on project details and a predicted cost, 
            providing meaningful insights and percentage breakdowns of different costs.

        - generate_conclusion_disclaimer(input_data: dict, prediction: dict) -> dict:
            Generates a professional conclusion for the report and includes a disclaimer regarding 
            the use of early cost predictions and potential cost fluctuations.

    Usage:
    ------
        The `openai_api_handler` module is intended for use in Python applications that require 
        AI-generated construction cost prediction reports. It integrates with OpenAI's GPT-4o-mini 
        model to generate detailed, structured JSON reports tailored for professional use 
        by quantity surveyors. 

    Environment Configuration:
    --------------------------
        Ensure that the environment is configured with the necessary API credentials:
        - The OpenAI API key must be set as an environment variable (`OPENAI_API_KEY`).
        - The `openai` Python package must be installed in the environment.
        - The module depends on `helper.clean_and_parse_json()` to ensure valid JSON output.

    Note:
    -----
        - This module abstracts the complexity of making OpenAI API calls, ensuring a streamlined 
          process for generating early cost prediction reports.
        - The generated reports are formatted strictly in JSON and do not include additional text.
        - The functions maintain a formal surveyor's perspective while avoiding direct references 
          to "machine learning models."
"""




# importing library
import json
import re
import os

# importing the opan-ai liabrary
import openai


# import custom modules from custom packages
from . import validator




# defining the key
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")




# -------------------------------------------------------------------------------|
# -------------------------------------------------------------------------------|
#                                                                                |
#   OpenAI API Handler Functions                                                 |
#                                                                                |
# -------------------------------------------------------------------------------|
# -------------------------------------------------------------------------------|

# function to generate response
def generate_comment(
        hints: str = ""
    ) -> dict:
    """
        Generate a patient-style dental comment for booking an appointment using OpenAI.

        This function produces a comment written as if the patient themselves is
        explaining their dental symptoms, concerns, and reason for requesting an appointment.
        Optional hints from the patient can be prioritized in the comment.

        Parameters
        ----------
            hints : str, optional
                Optional text provided by the patient, describing dental symptoms, pain, or reason 
                for appointment. Default is empty.

        Returns
        -------
            dict
                JSON with a single field:
                    {
                        "comment": <patient-written dental comment>
                    }

        Example
        -------
            >>> hints = "Severe tooth pain since yesterday, swelling on upper gum."
            >>> result = generate_comment(hints)
            >>> print(result)
            {
                "comment": "I have severe tooth pain that started yesterday, and my upper gum is swollen. I would like to book a dental appointment as soon as possible for an examination and treatment."
            }

            >>> result = generate_comment()
            >>> print(result)
            {
                "comment": "I am experiencing tooth sensitivity and occasional gum discomfort, and I would like to schedule a dental check-up to understand the cause and receive appropriate care."
            }
    """

    # Set the OpenAI API key
    openai.api_key = OPENAI_API_KEY

    # Expected JSON output
    sample_output_format = {
        "comment": "Patient-written comment describing dental symptoms and reason for booking appointment."
    }

    # Build the user message
    user_message = (
        "Write a comment as if the patient is explaining why they are booking a dental appointment. "
        "Include specific dental symptoms, concerns, and reason for visit. The comment must be in JSON with a single field 'comment'.\n\n"
        "### Output Requirements:\n"
        f"{sample_output_format}\n"
        "- The comment should sound like a real patient writing to the dental clinic.\n"
        "- Focus on dental issues: teeth, gums, pain, cavities, swelling, sensitivity, bleeding, or discomfort.\n"
        "- Use simple, natural language suitable for clinical staff to understand.\n"
        "- Do not include any extra text outside the JSON."
    )

    # Prioritize hints if provided
    if hints:
        user_message += (
            "\n\n### Patient Hints:\n"
            "- Include and prioritize the following keywords or descriptions in the dental comment:\n"
            f"{hints}"
        )

    # Messages for OpenAI
    messages = [
        {
            "role": "system",
            "content": (
                "You are an assistant that writes comments exactly as a patient would when booking a dental appointment. "
                "Focus on natural language, clarity, and including any provided hints. The comment should clearly mention "
                "dental-related issues and symptoms."
            )
        },
        {
            "role": "user",
            "content": user_message
        }
    ]

    # Call OpenAI API
    response = openai.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages,
        response_format={"type": "json_object"}
    )

    # Extract JSON string
    openai_response = response.choices[0].message.content

    # validate and extract the comment
    comment = validator.extract_and_validate_comment(openai_response)

    # return structured JSON
    return {
        "generated-comment": comment
    }


