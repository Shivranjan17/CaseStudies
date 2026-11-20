from models.ai_model import (
    AstronautRequest,
    AstronautAnalysis
)


def evaluate_astronaut(
    request: AstronautRequest
) -> AstronautAnalysis:

    age_eligible = (
        25 <= request.age <= 55
    )

    training_eligible = (
        request.training_hours >= 200
    )

    medical_eligible = (
        request.medical_clearance
    )

    if request.mission_type == "Exploration":
        experience_eligible = (
            request.previous_missions >= 1
        )
    else:
        experience_eligible = True

    failed_checks = []

    if not age_eligible:
        failed_checks.append("Age Check")

    if not training_eligible:
        failed_checks.append("Training Hours Check")

    if not medical_eligible:
        failed_checks.append("Medical Clearance Check")

    if not experience_eligible:
        failed_checks.append("Mission Experience Check")

    if (
        age_eligible
        and training_eligible
        and medical_eligible
        and experience_eligible
    ):
        risk_level = "LOW"

    elif not medical_eligible:
        risk_level = "HIGH"

    else:
        risk_level = "MEDIUM"

    return AstronautAnalysis(
        age_eligible=age_eligible,
        training_eligible=training_eligible,
        medical_eligible=medical_eligible,
        experience_eligible=experience_eligible,
        failed_checks=failed_checks,
        risk_level=risk_level
    )