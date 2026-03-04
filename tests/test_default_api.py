# coding: utf-8

from fastapi.testclient import TestClient


from pydantic import Field  # noqa: F401
from typing import Any, Optional  # noqa: F401
from typing_extensions import Annotated  # noqa: F401
from uuid import UUID  # noqa: F401
from mod_dlm_server.models.element_create import ElementCreate  # noqa: F401
from mod_dlm_server.models.prefab_element import PrefabElement  # noqa: F401


def test_get_element(client: TestClient):
    """Test case for get_element

    Get an element
    """

    headers = {
        "apiKey": "special-key",
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "GET",
    #    "/element".format(id=UUID('38400000-8cf0-11bd-b23e-10b96e4ef00d')),
    #    headers=headers,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200


def test_create_element(client: TestClient):
    """Test case for create_element

    Create a new element
    """
    element_create = {"bounding_box":{"max":["","",""]},"images":["https://example.com/images/clt-wall-front.png"],"installation_and_connectivity":"","dimensional":{"depth":{"min":10,"max":20},"thickness":{"min":10,"max":20},"length":{"min":10,"max":20},"width":{"min":10,"max":20},"radius":{"min":10,"max":20},"height":{"min":10,"max":20}},"structural_properties":{"wind_load_resistance":"2.5–4.0 kPa","load_bearing_capacity":{"maximum_load":5,"force_unit":"kN","load_distribution":"point","test_standard":"EN 1991-1-1"},"deflection_limit":0.8008281904610115,"seismic_resistance":"0.167g < SDS ≤ 0.33g","safety_factor":1.6027456183070403},"lifecycle_and_maintenance":{"maintenance_requirements":"Regular cleaning and inspection.","warranty":"10 years warranty.","expected_lifespan":50},"description":"This CLT wall panel is suitable for multi-story residential buildings and meets fire resistance standards.","documentation_and_compliance":{"technical_specifications":"technicalSpecifications","certifications":{"certification_types":["certificationTypes","certificationTypes"],"regulatory_approvals":["regulatoryApprovals","regulatoryApprovals"]}},"sustainability":"","product_category":{"ifc_compatible_elements":["IfcWall","IfcWall"],"building_system":"Facade","category":"Structural Insulated Panels (SIPs)"},"bim_model_url":"https://example.com/models/clt-wall.ifc","aesthetic_and_customization_options":{"color_options":["colorOptions","colorOptions"],"texture":"texture","modular_adaptability":"modularAdaptability"},"performance":{"thermal_transmittance":0.29316259610058903,"fire_resistance":{"reaction_to_fire_classification":"A1","fire_resistance_duration":"30min"},"acoustic_properties":{"spectrum_adaptation_term":5.637376656633329,"weighted_sound_reduction_index":5.962133916683182},"air_tightness":0.23021358869347652,"vapor_permeability":0.7061401241503109},"material":{"finish_material":"Steel","structural_material":"Steel"},"ifc_type":"IfcWallStandardCase","name":"Cross-Laminated Timber Wall Panel","version_metadata":{"last_updated":"2000-01-23T04:56:07.000+00:00","version":"version","status":"draft"},"economic_factors":{"manufacturing_lead_time":21,"currency":"EUR","cost_per_unit":180.5}}

    headers = {
        "apiKey": "special-key",
        "Authorization": "Bearer special-key",
    }
    # uncomment below to make a request
    #response = client.request(
    #    "POST",
    #    "/element",
    #    headers=headers,
    #    json=element_create,
    #)

    # uncomment below to assert the status code of the HTTP response
    #assert response.status_code == 200

