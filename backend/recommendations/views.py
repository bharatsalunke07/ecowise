
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status


WASTE_RECOMMENDATIONS = {
    "Glass": {
        "reuse": [
            "Reuse clean glass jars for storing spices, grains, or other household items.",
            "Use suitable glass containers as decorative pieces or small planters."
        ],
        "recycling": [
            "Separate glass from other household waste.",
            "Send recyclable glass to an authorized glass recycling facility."
        ],
        "disposal": [
            "Do not throw broken glass loosely into household waste.",
            "Wrap broken glass securely and label it before disposal."
        ]
    },

    "E-Waste": {
        "reuse": [
            "Check whether the electronic device can be repaired.",
            "Reuse working components only when they are compatible and safe."
        ],
        "recycling": [
            "Take unwanted electronic devices to an authorized e-waste collection centre.",
            "Use an authorized recycler for batteries and electronic components."
        ],
        "disposal": [
            "Never burn or dismantle electronic waste at home.",
            "Keep damaged batteries separate and away from heat."
        ]
    },

    "Metal": {
        "reuse": [
            "Reuse suitable metal containers for storage.",
            "Use safe, clean metal items for household or craft purposes."
        ],
        "recycling": [
            "Separate metal waste from general household waste.",
            "Send recyclable metal to a scrap collection or recycling facility."
        ],
        "disposal": [
            "Handle sharp metal edges carefully.",
            "Do not leave rusty or sharp metal objects where they can cause injuries."
        ]
    },

    "Organic": {
        "reuse": [
            "Convert suitable fruit and vegetable scraps into compost.",
            "Use compost to improve garden soil."
        ],
        "recycling": [
            "Separate biodegradable waste for composting.",
            "Use a suitable community or household composting system."
        ],
        "disposal": [
            "Avoid mixing organic waste with plastic and electronic waste.",
            "Dispose of unsuitable organic waste through the local waste collection system."
        ]
    },

    "Paper": {
        "reuse": [
            "Reuse blank sides of paper for notes and rough work.",
            "Use clean cardboard boxes for storage or packaging."
        ],
        "recycling": [
            "Keep clean and dry paper separate from wet waste.",
            "Send recyclable paper and cardboard to a paper recycling facility."
        ],
        "disposal": [
            "Avoid mixing paper with food waste or liquids.",
            "Dispose of contaminated paper according to local waste collection rules."
        ]
    },

    "Plastic": {
        "reuse": [
            "Reuse clean, suitable containers for their intended purpose.",
            "Use durable plastic containers for storage when they are safe for reuse."
        ],
        "recycling": [
            "Separate recyclable plastic according to local collection guidelines.",
            "Clean and dry recyclable containers before handing them over."
        ],
        "disposal": [
            "Avoid burning plastic because it can release harmful fumes.",
            "Do not reuse damaged or unsuitable plastic containers for food."
        ]
    }
}


@api_view(["GET"])
@permission_classes([IsAuthenticated])
def get_recommendations(request):
    category = request.query_params.get("category", "").strip()

    if not category:
        return Response(
            {"error": "Please provide a waste category."},
            status=status.HTTP_400_BAD_REQUEST
        )

    recommendation = WASTE_RECOMMENDATIONS.get(category)

    if recommendation is None:
        return Response(
            {"error": "Unsupported waste category."},
            status=status.HTTP_404_NOT_FOUND
        )

    return Response({
        "category": category,
        "recommendations": recommendation
    }, status=status.HTTP_200_OK)
