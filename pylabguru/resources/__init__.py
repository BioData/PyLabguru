# Core Resources
from .antibodies import AntibodiesResource
from .attachments import AttachmentsResource
from .bacteria import BacteriaResource
from .boxes import BoxesResource
from .cell_lines import CellLinesResource
from .comments import CommentsResource
from .companies import CompaniesResource
from .compounds import CompoundsResource
from .datasets import DatasetsResource
from .documents import DocumentsResource
from .events import EventsResource
from .experiments import ExperimentsResource
from .flags import FlagsResource
from .flies import FliesResource
from .fungi import FungiResource
from .genes import GenesResource
from .instruments import InstrumentsResource
from .lipids import LipidsResource
from .materials import MaterialsResource
from .milestones import MilestonesResource
from .notes import NotesResource
from .papers import PapersResource
from .plants import PlantsResource
from .plasmids import PlasmidsResource
from .plates import PlatesResource
from .primers import PrimersResource
from .projects import ProjectsResource
from .proteins import ProteinsResource
from .protocols import ProtocolsResource
from .reports import ReportsResource
from .seeds import SeedsResource
from .sequences import SequencesResource
from .sops import SopsResource
from .stocks import StocksResource
from .storages import StoragesResource
from .tags import TagsResource
from .teams import TeamsResource
from .tissues import TissuesResource
from .units import UnitsResource
from .vectors import VectorsResource
from .viruses import VirusesResource
from .visualizations import VisualizationsResource
from .webhooks import WebhooksResource
from .workflows import WorkflowsResource
from .worms import WormsResource
from .yeasts import YeastsResource

# Maintenance System
from .maintenance_events import MaintenanceEventsResource
from .maintenance_templates import MaintenanceTemplatesResource
from .maintenance_types import MaintenanceTypesResource
from .maintenances import MaintenancesResource

# Rodent Management
from .rodent_cages import RodentCagesResource
from .rodent_specimens import RodentSpecimensResource
from .rodent_strains import RodentStrainsResource

# Legacy/Additional Resources (may not have direct API endpoints)
from .alignments import AlignmentsResource
from .figures import FiguresResource
from .lineitems import LineitemsResource
from .members import MembersResource
from .messages import MessagesResource
from .orders import OrdersResource
from .organisms import OrganismsResource
from .recipes import RecipesResource
from .specimen_treatments import SpecimenTreatmentsResource
from .whiteboard_posts import WhiteboardPostsResource
from .zebrafish import ZebrafishResource

# New API Resources (v6.12+)
from .collections import CollectionsResource, CollectionItemsResource
from .elements import ElementsResource
from .measurements import MeasurementsResource
from .pool_events import PoolEventsResource
from .sections import SectionsResource
from .shopping_lists import ShoppingListsResource

__all__ = [
    # Core Resources
    'AntibodiesResource',
    'AttachmentsResource',
    'BacteriaResource',
    'BoxesResource',
    'CellLinesResource',
    'CommentsResource',
    'CompaniesResource',
    'CompoundsResource',
    'DatasetsResource',
    'DocumentsResource',
    'EventsResource',
    'ExperimentsResource',
    'FlagsResource',
    'FliesResource',
    'FungiResource',
    'GenesResource',
    'InstrumentsResource',
    'LipidsResource',
    'MaterialsResource',
    'MilestonesResource',
    'NotesResource',
    'PapersResource',
    'PlantsResource',
    'PlasmidsResource',
    'PlatesResource',
    'PrimersResource',
    'ProjectsResource',
    'ProteinsResource',
    'ProtocolsResource',
    'ReportsResource',
    'SeedsResource',
    'SequencesResource',
    'SopsResource',
    'StocksResource',
    'StoragesResource',
    'TagsResource',
    'TeamsResource',
    'TissuesResource',
    'UnitsResource',
    'VectorsResource',
    'VirusesResource',
    'VisualizationsResource',
    'WebhooksResource',
    'WorkflowsResource',
    'WormsResource',
    'YeastsResource',
    
    # Maintenance System
    'MaintenanceEventsResource',
    'MaintenanceTemplatesResource',
    'MaintenanceTypesResource',
    'MaintenancesResource',
    
    # Rodent Management
    'RodentCagesResource',
    'RodentSpecimensResource',
    'RodentStrainsResource',
    
    # Legacy/Additional Resources
    'AlignmentsResource',
    'FiguresResource',
    'LineitemsResource',
    'MembersResource',
    'MessagesResource',
    'OrdersResource',
    'OrganismsResource',
    'RecipesResource',
    'SpecimenTreatmentsResource',
    'WhiteboardPostsResource',
    'ZebrafishResource',

    # New API Resources (v6.12+)
    'CollectionsResource',
    'CollectionItemsResource',
    'ElementsResource',
    'MeasurementsResource',
    'PoolEventsResource',
    'SectionsResource',
    'ShoppingListsResource'
]