"""
Script for creating early testing contracts for Contract service.

This script does the following things:
- Creates an early testers group for the organization
- Clones contracts for use in early testing
- Adds the early testing group to cloned contracts
- Adds unicorns to the early testing group
"""

from __future__ import annotations

import argparse
import datetime
import json
import logging
import uuid
from typing import Any

import requests
from rich_argparse import RawDescriptionRichHelpFormatter

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)-8s %(message)s")
logger = logging.getLogger(__name__)

PROD_ACCINT = "accint.io"
TEST3_ACCINT = "test3.accint.io"
ACCINT: str = ""


def get_organization(
    org_id: uuid.UUID,
    ) -> dict[str, Any]:
    """Get the organization from the Organization service.

    Args:
        org_id (uuid.UUID): The organization ID to retrieve.

    Returns:
        dict[str, Any]: The organization data.
    """
    url = f"https://organizations.{ACCINT}/fhir/organization/{org_id}"
    headers = {
        "X-ACP-CLIENTID": "chimera-postman-clientid",
        "X-ACP-SCOPE": "chimera-postman-scope",
        "X-ACP-OAUTH2TOKEN": "chimera-postman-oauth2token",
        "X-ACP-PARTITION": "prod.demo",
        "Accept": "application/hal+json",
        "Content-Type": "application/fhir+json"
    }
    response = requests.get(url, headers=headers)
    if not response.ok:
        logger.error(f"Failed to get organization '{org_id}'.")
        raise Exception("Get organization failed.")
    body = response.json()
    return body


def get_group(
    group_id: uuid.UUID
    ) -> dict[str, Any]:
    """Get a group by GroupID via the Group service.

    Args:
        group_id (uuid.UUID): The Group ID of the group.

    Returns:
        dict: The group data.
    """
    url = f"https://group.{ACCINT}/api/fhir/Group/{group_id}"
    headers = {
        "X-ACP-CLIENTID": "singularity",
        "X-ACP-SCOPE": "singularity-team",
        "X-ACP-OAUTH2TOKEN": "postman-token",
        "X-ACP-PARTITION": "prod.live",
        "X-ACP-SUB": "generic-postman",
        "Accept": "application/hal+json",
        "Content-Type": "application/fhir+json"
    }
    if ACCINT == TEST3_ACCINT:
        headers["X-ACP-PARTITION"] = "test3.test"
    response = requests.get(url, headers=headers)
    if not response.ok:
        logger.error(f"Failed to get group: '{group_id}'.")
        raise Exception("Get Group failed.")
    body = response.json()
    return body


def create_group_for_org(
    group_name: str,
    org_id: uuid.UUID,
    ) -> uuid.UUID:
    """Create a group via the Group service.

    Args:
        group_name (str): The name of the group to create.
        org_id (uuid.UUID): The organization ID the group belongs to.

    Returns:
        uuid.UUID: The ID of the newly created group.
    """
    url = f"https://group.{ACCINT}/api/fhir/Group"
    headers = {
        "X-ACP-CLIENTID": "singularity",
        "X-ACP-SCOPE": "singularity-team",
        "X-ACP-OAUTH2TOKEN": "postman-token",
        "X-ACP-PARTITION": "prod.live",
        "X-ACP-SUB": "generic-postman",
        "Accept": "application/hal+json",
        "Content-Type": "application/fhir+json"
    }
    if ACCINT == TEST3_ACCINT:
        headers["X-ACP-PARTITION"] = "test3.test"
    data = {
        "active": True,
        "actual": True,
        "name": group_name,
        "type": "person",
        "managingEntity": {
            "identifier": {
            "value": f"{org_id}",
            "use": "official"
            },
            "reference": f"Organization/{org_id}"
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if not response.ok:
        logger.error(f"Failed to create group '{group_name}' for OrganizationID: '{org_id}'.")
        raise Exception("Group creation failed.")
    body = response.json()
    group_id = uuid.UUID(body["identifier"][0]["value"])
    logger.info(f"Created group '{group_name}' ({group_id}) for OrgID {org_id}")
    return group_id


def get_contract(contract_id: uuid.UUID) -> dict[str, Any]:
    """Retrieve a contract by ContractID.

    Args:
        contract_id (uuid.UUID): The contract ID to retrieve.

    Returns:
        dict: The contract data.
    """
    url = f"https://contract.{ACCINT}/api/fhir/Contract/{contract_id}"
    headers = {
        "X-ACP-CLIENTID": "chimera-postman-clientid",
        "X-ACP-SCOPE": "chimera-postman-scope",
        "X-ACP-OAUTH2TOKEN": "chimera-postman-oauth2token"
    }
    response = requests.get(url, headers=headers)
    if not response.ok:
        logger.error(f"Failed to get contract '{contract_id}'.")
        raise Exception("Get contract failed.")
    body = response.json()
    return body


def create_contract(contract_data: dict[str, Any]) -> uuid.UUID:
    """Create a new contract with the given data.

    Args:
        contract_data (dict): The data for the new contract.

    Returns:
        uuid.UUID: The ID of the newly created contract.
    """
    url = f"https://contract.{ACCINT}/api/fhir/Contract"
    headers = {
        "X-ACP-CLIENTID": "chimera-postman-clientid",
        "X-ACP-SCOPE": "chimera-postman-scope",
        "X-ACP-OAUTH2TOKEN": "chimera-postman-oauth2token",
        "Content-Type": "application/fhir+json",
        "If-Match": 'W/"8"',
    }
    response = requests.post(url, json=contract_data, headers=headers)
    if not response.ok:
        logger.error("Failed to create contract.")
        raise Exception("Create contract failed.")
    body = response.json()
    contract_id = uuid.UUID(body["id"])
    contract_name = body["title"]
    logger.info(f"Created contract '{contract_name}' ({contract_id})")
    return contract_id


def get_eligibility_rules(org_id: uuid.UUID, contract_id: uuid.UUID) -> dict[str, Any]:
    """Retrieve eligibility rules for a given organization's contract.

    Args:
        contract_id (uuid.UUID): The contract ID to retrieve eligibility rules for.

    Returns:
        list[dict]: List of eligibility rules for the customer
    """
    url = f"https://rule-config.{ACCINT}/api/GenericRuleConfiguration?organization={org_id}"
    headers = {
        "X-ACP-CLIENTID": "chimera-postman-clientid",
        "X-ACP-SCOPE": "chimera-postman-scope",
        "X-ACP-OAUTH2TOKEN": "chimera-postman-oauth2token",
        "Content-Type": "application/fhir+json"
    }
    response = requests.get(url, headers=headers)
    body =response.json()
    for rule in body["genericRuleConfigurationList"]:
        action_params = rule["actionStatements"][0]["actionParameters"][0]
        if rule["targetResourceType"] == "Contract" and \
           rule["actionsEnabled"] and \
           rule["actionStatements"][0]["actionType"] == "CONTRACT_EVALUATION" and \
           action_params["parameterId"] == "contractId" and \
           action_params["parameterValue"] == str(contract_id):
            return rule
    return {}


def create_eligibility_rules(rules: dict[str, Any]) -> uuid.UUID:
    """Create a new eligibility rule with the given data.

    Args:
        rules (dict): The data for the new eligibility rule.

    Returns:
        uuid.UUID: The ID of the newly created eligibility rule.
    """
    url = f"https://rule-config.{ACCINT}/api/GenericRuleConfiguration/"
    headers = {
        "X-ACP-CLIENTID": "chimera-postman-clientid",
        "X-ACP-SCOPE": "chimera-postman-scope",
        "X-ACP-OAUTH2TOKEN": "chimera-postman-oauth2token",
        "Content-Type": "application/json",
    }
    response = requests.post(url, json=rules, headers=headers)
    if not response.ok:
        logger.error("Failed to create eligiblity rules.")
        raise Exception("Create eligiblity rules failed.")
    body = response.json()
    rule_id = uuid.UUID(body["id"])
    rule_name: str = body["name"]
    rule_org = uuid.UUID(body["organization"]["reference"][13:])
    logger.info(f"Created eligibility rules '{rule_name}' ({rule_id}) for OrgID {rule_org}")
    return rule_id


def clone_contract_for_early_testing(
    org_id: uuid.UUID,
    contract_id: uuid.UUID,
    group_id: uuid.UUID,
    start_date: datetime.date,
    end_date: datetime.date
    ) -> None:
    """Clone a contract for early testing via the Contract service.

    Args:
        org_id (uuid.UUID): The organization ID the contract belongs to.
        contract_id (uuid.UUID): The contract ID to clone.
        group_id (uuid.UUID): The early testers group ID.
        start_date (datetime.date): The start date for the early testing contract.
        end_date (datetime.date): The end date for the early testing contract.
    """
    # Get the contract to clone
    contract = get_contract(contract_id)

    # Get rules to ensure they exist
    rules= get_eligibility_rules(org_id=org_id, contract_id=contract_id)
    if len(rules) == 0:
        logger.error(f"Contract {contract_id} has no eligibility rules.")
        raise Exception("No eligiblity rules for contract.")

    # Ensure contract belongs to the org_id
    org_ref = contract["subject"][0]["reference"]
    if not org_ref.startswith("Organization/") or org_ref[13:] != str(org_id):
        logger.error(f"OrganizationID: '{org_id}' does not match contract {contract_id}.")
        raise Exception("OrganizationID does not match retrieved contract.")

    # Ensure contract is active
    if contract["status"] != "executed":
        logger.error(f"Contract {contract_id} status '{contract["status"]}' not active.")
        raise Exception("Contract not active.")

    # Remove the ID and Meta elements from the existing contract and update title
    del(contract["id"])
    del(contract["meta"])
    new_contract_name = contract["title"] + " (Early Testing)"

    contract["title"] = new_contract_name
    contract["applies"]["start"] = str(start_date)
    contract["applies"]["end"] = str(end_date)
    # Create new contract for early testing
    new_contract_id = create_contract(contract)

    # Modify the existing eligibility rules for early testing
    del(rules["id"])
    del(rules["meta"])
    rules["name"] = new_contract_name
    rules["actionStatements"][0]["actionParameters"][0]["parameterValue"] = str(new_contract_id)

    # Add group requirement to rules
    frag = {
        "operation": "AND",
        "configuredRule": {
            "ruleId": "Base.HasGroupMembership",
            "parameters": [
                {
                    "parameterId": "group",
                    "parameterValue": str(group_id)
                }
            ]
        }
    }
    rules["actionStatements"][0]["configuredRuleWrappers"].append(frag)

    # Create eligiblity rules for cloned contract
    create_eligibility_rules(rules)
    return


def add_member_to_group(
    group_id: uuid.UUID,
    member_id: uuid.UUID,
    start: datetime.date,
    end: datetime.date) -> None:
    """Add a member to a group via the GroupMembership service.

    Args:
        group_id (uuid.UUID): The group ID to add the member to.
        member_id (uuid.UUID): The PersonID of the member to add to the group.
        start (datetime.date): The start date for the membership.
        end (datetime.date): The end date for the membership.
    """
    url = f"https://group.{ACCINT}/api/fhir/GroupMembership/"
    headers = {
        "X-ACP-CLIENTID": "singularity",
        "X-ACP-SCOPE": "singularity-team",
        "X-ACP-OAUTH2TOKEN": "postman-token",
        "X-ACP-PARTITION": "prod.live",
        "X-ACP-SUB": "generic-postman",
        "Accept": "application/hal+json",
        "Content-Type": "application/fhir+json"
    }
    if ACCINT == TEST3_ACCINT:
        headers["X-ACP-PARTITION"] = "test3.test"
    data = {
        "inactive": False,
        "period": {
            "start": str(start),
            "end": str(end),
        },
        "group": {
            "reference": "Group/" + str(group_id),
            "type": "Group",
            "identifier": {
                "use": "official",
                "value": str(group_id),
            }
        },
        "entity": {
            "reference": "Patient/" + str(member_id),
            "identifier": {
                "use": "official",
                "value": str(member_id),
            }
        }
    }
    response = requests.post(url, json=data, headers=headers)
    if not response.ok:
        error_response = json.loads(response.text, indent=2)
        logger.error(
            f"Failed to add PersonID: '{member_id}' to Early Testers group "
            f"'{group_id}': {error_response}."
        )
        raise Exception("Add person to group failed.")
    logger.info(f"Add personID {member_id} to group {group_id}.")
    return


def create_early_testing_contracts(
        org_id: uuid.UUID,
        start_date: datetime.date,
        end_date: datetime.date,
        group_id: uuid.UUID | None,
        contract_ids: list[uuid.UUID],
        unicorn_ids: list[uuid.UUID]
    ):
    """Create early tester contracts for the given organization.

    Preconditions:
        - The organization with org_id exists.
        - The contract_ids must exist and be active within the organization.
        - The unicorn_ids must correspond to valid PersonIDs.
        - If group_id is provided, it must correspond to an existing group within the organization.
        - If the group_id is not provided, a new early testers group will be created.

    Args:
        org_id (uuid.UUID): The organization ID.
        start_date (datetime.date): The start date for the contracts.
        end_date (datetime.date): The end date for the contracts.
        group_id (uuid.UUID | None): The early tester group ID.
        contract_ids (list[uuid.UUID]): List of contract IDs to clone.
        unicorn_ids (list[uuid.UUID]): List of unicorn PersonIDs to add to the group
    """
    # Get the organization to ensure it exists and to get the name
    org = get_organization(org_id=org_id)
    org_name = org["name"]
    assert org_name is not None

    if group_id is None:
        # If group is not specified, create it
        group_name = org_name + " Early Testers"
        group_id = create_group_for_org(group_name, org_id)
    else:
        # If group is specified, make sure it belongs to the organization
        group = get_group(group_id=group_id)
        group_name = group["name"]
        group_org = uuid.UUID(group["managingEntity"]["identifier"]["value"])
        if group_org != org_id:
            logger.error(
                f"GroupID '{group_id}' ({group_name}) does not belong to "
                f"OrganizationID '{org_id}'."
            )
            raise Exception("Group does not belong to organization.")

    assert group_id is not None
    assert contract_ids is not None
    assert unicorn_ids is not None

    # Log critical information about org, group, start/end date, contracts and unicorns
    logger.info(f"    org_id:      {org_id}")
    logger.info(f"    org_name:    {org_name}")
    logger.info(f"    start_date:  {start_date}")
    logger.info(f"    end_date:    {end_date}")
    logger.info(f"    group_id:    {group_id}")
    logger.info(f"    group_name:  {group_name}")
    for c in contract_ids:
        logger.info(f"    contract_id: {c}")
    for u in unicorn_ids:
        logger.info(f"    unicorn_id:  {u}")

    # Clone all the contracts for early testing
    for contract_id in contract_ids:
        clone_contract_for_early_testing(
            org_id=org_id,
            contract_id=contract_id,
            group_id=group_id,
            start_date=start_date,
            end_date=end_date
        )

    # Add the members to the group.
    # NOTE: this must be done last to avoid having to run contract eligiblity rules
    for member_id in unicorn_ids:
        add_member_to_group(group_id, member_id, start_date, end_date)
    return


def uuid_type(value: str) -> uuid.UUID:
    """
    Converts a string value to a uuid.UUID object.
    Raises ValueError if the string is not a valid UUID.
    """
    try:
        return uuid.UUID(value)
    except ValueError:
        raise argparse.ArgumentTypeError(f"'{value}' is not a valid UUID")


def main() -> None:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=RawDescriptionRichHelpFormatter
    )
    parser.add_argument(
        "-v",
        "--env",
        type=str.lower,
        action="store",
        required=True,
        nargs=1,
        choices=("test3", "prod"),
        help="Environment where early testing contracts are to be created."
    )
    parser.add_argument(
        "-o",
        "--orgid",
        type=uuid_type,
        required=True,
        help="Organization ID to use when cloning contracts for early testing."
    )
    parser.add_argument(
        "-s",
        "--start-date",
        type=lambda d: datetime.datetime.strptime(d, "%Y-%m-%d").date(),
        required=True,
        help="Starting date for early testing contract (YYYY-MM-DD)."
    )
    parser.add_argument(
        "-e",
        "--end-date",
        type=lambda d: datetime.datetime.strptime(d, "%Y-%m-%d").date(),
        required=True,
        help="End date for early testing contract (YYYY-MM-DD)."
    )
    parser.add_argument(
        "-g",
        "--early-tester-group-id",
        type=uuid_type,
        help="Group ID for the organization's early testers group."
    )
    parser.add_argument(
        "-c",
        "--contractid",
        type=uuid_type,
        action="append",
        required=True,
        help="Contract ID to clone for early testing."
    )
    parser.add_argument(
        "-u",
        "--unicornid",
        type=uuid_type,
        action="append",
        required=True,
        help="PersonID of unicrons to enable for early testing."
    )
    args = parser.parse_args()

    if args.end_date < args.start_date:
        parser.error("End date must be after start date.")

    global ACCINT
    if args.env[0].lower() == "test3":
        ACCINT= TEST3_ACCINT
    elif args.env[0].lower() == "prod":
        ACCINT = PROD_ACCINT
    assert(ACCINT != "")
    logger.info(f"Using environment: {args.env[0].upper()}")

    create_early_testing_contracts(
        org_id=args.orgid,
        start_date=args.start_date,
        end_date=args.end_date,
        group_id=args.early_tester_group_id,
        contract_ids=args.contractid,
        unicorn_ids=args.unicornid
    )


if __name__ == "__main__":
    main()
