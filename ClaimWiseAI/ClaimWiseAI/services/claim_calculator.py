def calculate_claim(request):

    # Depreciation Rate

    if request.vehicle_age_years <= 2:

        depreciation_rate = 5

    elif request.vehicle_age_years <= 5:

        depreciation_rate = 15

    else:

        depreciation_rate = 30

    # Depreciation Amount

    depreciation_amount = (
        request.claimed_repair_cost
        * depreciation_rate
    ) / 100

    # Eligible Amount

    eligible_repair_amount = (
        request.claimed_repair_cost
        - depreciation_amount
    )

    # Coverage Cap

    covered_amount = min(
        eligible_repair_amount,
        request.coverage_limit
    )

    # Deductible

    deductible = 2000

    if (
        request.customer_category
        == "Premium"
    ):
        deductible = 1800

    # Claim Payout

    claim_payout = max(
        0,
        covered_amount -
        deductible
    )

    # Inspection Fee

    inspection_fee = 1000

    gst = (
        inspection_fee * 18
    ) / 100

    inspection_fee_with_gst = (
        inspection_fee + gst
    )

    # Net Benefit

    net_customer_benefit = (
        claim_payout -
        inspection_fee_with_gst
    )

    # No Claim Bonus

    no_claim_bonus = 0

    if request.claim_filed is False:

        no_claim_bonus = (
            request.next_renewal_base_premium
            * 20
        ) / 100

    return {

        "customer_name":
            request.customer_name,

        "depreciation_rate":
            depreciation_rate,

        "depreciation_amount":
            round(
                depreciation_amount,
                2
            ),

        "eligible_repair_amount":
            round(
                eligible_repair_amount,
                2
            ),

        "covered_amount":
            round(
                covered_amount,
                2
            ),

        "deductible":
            round(
                deductible,
                2
            ),

        "claim_payout":
            round(
                claim_payout,
                2
            ),

        "inspection_fee":
            round(
                inspection_fee,
                2
            ),

        "gst":
            round(
                gst,
                2
            ),

        "net_customer_benefit":
            round(
                net_customer_benefit,
                2
            ),

        "no_claim_bonus":
            round(
                no_claim_bonus,
                2
            )
    }