from pydantic import validator
from typing import List, Optional, Union, Literal, Any
from sdks.novavision.src.base.model import (
    Package, Image, Inputs, Outputs, Configs, Response, Request, Output, Input, Config
)


class InputImage1(Input):
    name: Literal["InputImage1"] = "InputImage1"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get("value")
        if isinstance(value, list):
            return "list"
        return "object"

    class Config:
        title = "Image 1"


class InputImage2(Input):
    name: Literal["InputImage2"] = "InputImage2"
    value: Union[List[Image], Image]
    type: str = "object"

    @validator("type", pre=True, always=True)
    def set_type_based_on_value(cls, value, values):
        value = values.get("value")
        if isinstance(value, list):
            return "list"
        return "object"

    class Config:
        title = "Image 2"


class InputSIFTMatchDetections(Input):
    name: Literal["InputSIFTMatchDetections"] = "InputSIFTMatchDetections"
    value: Optional[Any]
    type: Literal["object"] = "object"

    class Config:
        title = "SIFT Match Detections"


class OutputVisualizationMatches(Output):
    name: Literal["VisualizationMatches"] = "VisualizationMatches"
    value: Optional[Any]
    type: Literal["Image"] = "Image"

    class Config:
        title = "Visualization Matches"


class MatchColorR(Config):
    """Red channel value of the match line color (0-255). Default is 0."""
    name: Literal["MatchColorR"] = "MatchColorR"
    value: int = 0
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Match Color R"
        json_schema_extra = {"shortDescription": "Red channel (0-255)"}


class MatchColorG(Config):
    """Green channel value of the match line color (0-255). Default is 255."""
    name: Literal["MatchColorG"] = "MatchColorG"
    value: int = 255
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Match Color G"
        json_schema_extra = {"shortDescription": "Green channel (0-255)"}


class MatchColorB(Config):
    """Blue channel value of the match line color (0-255). Default is 0."""
    name: Literal["MatchColorB"] = "MatchColorB"
    value: int = 0
    type: Literal["number"] = "number"
    field: Literal["textInput"] = "textInput"

    class Config:
        title = "Match Color B"
        json_schema_extra = {"shortDescription": "Blue channel (0-255)"}


class DrawMatchesConfigs(Configs):
    MatchColorR: MatchColorR
    MatchColorG: MatchColorG
    MatchColorB: MatchColorB


class DrawMatchesInputs(Inputs):
    InputImage1: InputImage1
    InputImage2: InputImage2
    InputSIFTMatchDetections: InputSIFTMatchDetections


class DrawMatchesOutputs(Outputs):
    VisualizationMatches: OutputVisualizationMatches


class DrawMatchesRequest(Request):
    inputs: Optional[DrawMatchesInputs]
    configs: DrawMatchesConfigs

    class Config:
        json_schema_extra = {"target": "configs"}


class DrawMatchesResponse(Response):
    outputs: DrawMatchesOutputs


class DrawMatches(Config):
    """
    Draws match lines between two images using SIFT match detections.
    Takes two original images and the OutputDetections from the SIFT Comparison block.
    Produces a side-by-side visualization with lines connecting matched keypoint pairs.
    """
    name: Literal["DrawMatches"] = "DrawMatches"
    value: Union[DrawMatchesRequest, DrawMatchesResponse]
    type: Literal["object"] = "object"
    field: Literal["option"] = "option"

    class Config:
        title = "Draw Matches"
        json_schema_extra = {"target": {"value": 0}, "shortDescription": "Visualize matched keypoints"}


class ConfigExecutor(Config):
    """
    Draw Matches — draws connection lines between matched keypoints across two images.
    No API key required. Runs entirely on the local machine using OpenCV.
    """
    name: Literal["ConfigExecutor"] = "ConfigExecutor"
    value: Union[DrawMatches]
    type: Literal["executor"] = "executor"
    field: Literal["dependentDropdownlist"] = "dependentDropdownlist"

    class Config:
        title = "Task"
        json_schema_extra = {"target": "value"}


class PackageConfigs(Configs):
    executor: ConfigExecutor


class PackageModel(Package):
    name: Literal["DrawMatches"] = "DrawMatches"
    configs: PackageConfigs
    type: Literal["component"] = "component"