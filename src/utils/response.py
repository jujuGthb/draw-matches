from sdks.novavision.src.helper.package import PackageHelper
from components.DrawMatches.src.models.PackageModel import (
    PackageModel,
    PackageConfigs,
    ConfigExecutor,
    DrawMatches,
    DrawMatchesResponse,
    DrawMatchesOutputs,
    OutputVisualizationMatches,
)


def build_response_draw_matches(context):
    visualization_matches = OutputVisualizationMatches(value=context.visualization_matches)

    outputs = DrawMatchesOutputs(
        VisualizationMatches=visualization_matches,
    )

    response = DrawMatchesResponse(outputs=outputs)
    executor = DrawMatches(value=response)
    configExecutor = ConfigExecutor(value=executor)
    packageConfigs = PackageConfigs(executor=configExecutor)
    package = PackageHelper(packageModel=PackageModel, packageConfigs=packageConfigs)

    return package.build_model(context)