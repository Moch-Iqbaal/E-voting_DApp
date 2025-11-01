import logging

import algokit_utils

logger = logging.getLogger(__name__)


# define deployment behaviour based on supplied app spec
def deploy() -> None:
    # Import the generated client. The generator produced `e_voting_client.py`.
    # Use the correct names exported there (AddCandidateArgs, EVotingFactory).
    from smart_contracts.artifacts.evoting.e_voting_client import (
        AddCandidateArgs,
        EVotingFactory,
    )

    algorand = algokit_utils.AlgorandClient.from_environment()
    deployer_ = algorand.account.from_environment("DEPLOYER")

    # Note: the generated factory class name is `EVotingFactory` (case-sensitive)
    factory = algorand.client.get_typed_app_factory(
        EVotingFactory, default_sender=deployer_.address
    )

    app_client, result = factory.deploy(
        on_update=algokit_utils.OnUpdate.AppendApp,
        on_schema_break=algokit_utils.OnSchemaBreak.AppendApp,
    )

    if result.operation_performed in [
        algokit_utils.OperationPerformed.Create,
        algokit_utils.OperationPerformed.Replace,
    ]:
        algorand.send.payment(
            algokit_utils.PaymentParams(
                amount=algokit_utils.AlgoAmount(algo=1),
                sender=deployer_.address,
                receiver=app_client.app_address,
            )
        )

    # Example: call `add_candidate` to add an initial candidate after deploy
    name = "Alice"
    response = app_client.send.add_candidate(args=AddCandidateArgs(name=name))
    logger.info(
        f"Called add_candidate on {app_client.app_name} ({app_client.app_id}) "
        f"with name={name}"
    )
    # Add one more candidate as requested
    second_name = "Bob"
    app_client.send.add_candidate(args=AddCandidateArgs(name=second_name))
    logger.info(
        f"Called add_candidate on {app_client.app_name} ({app_client.app_id}) "
        f"with name={second_name}"
    )
