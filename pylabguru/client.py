import requests
from typing import Dict, Any, Optional, Union
from urllib.parse import urljoin

from .auth import TokenAuth
from .exceptions import APIError, NotFoundError, ValidationError, RateLimitError

# Import all resources
from .resources import (
    # Core Resources
    AntibodiesResource, AttachmentsResource, BacteriaResource, BoxesResource,
    CellLinesResource, CommentsResource, CompaniesResource, CompoundsResource,
    DatasetsResource, DocumentsResource, EventsResource, ExperimentsResource,
    FlagsResource, FliesResource, FungiResource, GenesResource,
    InstrumentsResource, LipidsResource, MaterialsResource, MilestonesResource,
    NotesResource, PapersResource, PlantsResource, PlasmidsResource,
    PlatesResource, PrimersResource, ProjectsResource, ProteinsResource,
    ProtocolsResource, ReportsResource, SeedsResource, SequencesResource,
    SopsResource, StocksResource, StoragesResource, TagsResource,
    TeamsResource, TissuesResource, UnitsResource, VectorsResource,
    VirusesResource, VisualizationsResource, WebhooksResource, WorkflowsResource,
    WormsResource, YeastsResource,

    # Maintenance System
    MaintenanceEventsResource, MaintenanceTemplatesResource,
    MaintenanceTypesResource, MaintenancesResource,

    # Rodent Management
    RodentCagesResource, RodentSpecimensResource, RodentStrainsResource,

    # Legacy/Additional Resources
    AlignmentsResource, FiguresResource, LineitemsResource, MembersResource,
    MessagesResource, OrdersResource, OrganismsResource, RecipesResource,
    SpecimenTreatmentsResource, WhiteboardPostsResource, ZebrafishResource,

    # New API Resources (v6.12+)
    CollectionsResource, CollectionItemsResource, ElementsResource,
    MeasurementsResource, PoolEventsResource, SectionsResource, ShoppingListsResource
)


class LabguruClient:
    """Main client for interacting with the Labguru API."""
    
    def __init__(self, base_url: str, email: str, password: str, timeout: int = 30):
        """
        Initialize the Labguru client.
        
        Args:
            base_url: Base URL for the Labguru API
            email: User email for authentication
            password: User password for authentication
            timeout: Request timeout in seconds
        """
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.auth = TokenAuth(base_url, email, password)
        
        # Initialize core resource endpoints
        self.antibodies = AntibodiesResource(self)
        self.attachments = AttachmentsResource(self)
        self.bacteria = BacteriaResource(self)
        self.boxes = BoxesResource(self)
        self.cell_lines = CellLinesResource(self)
        self.comments = CommentsResource(self)
        self.companies = CompaniesResource(self)
        self.compounds = CompoundsResource(self)
        self.datasets = DatasetsResource(self)
        self.documents = DocumentsResource(self)
        self.events = EventsResource(self)
        self.experiments = ExperimentsResource(self)
        self.flags = FlagsResource(self)
        self.flies = FliesResource(self)
        self.fungi = FungiResource(self)
        self.genes = GenesResource(self)
        self.instruments = InstrumentsResource(self)
        self.lipids = LipidsResource(self)
        self.materials = MaterialsResource(self)
        self.milestones = MilestonesResource(self)
        self.notes = NotesResource(self)
        self.papers = PapersResource(self)
        self.plants = PlantsResource(self)
        self.plasmids = PlasmidsResource(self)
        self.plates = PlatesResource(self)
        self.primers = PrimersResource(self)
        self.projects = ProjectsResource(self)
        self.proteins = ProteinsResource(self)
        self.protocols = ProtocolsResource(self)
        self.reports = ReportsResource(self)
        self.seeds = SeedsResource(self)
        self.sequences = SequencesResource(self)
        self.sops = SopsResource(self)
        self.stocks = StocksResource(self)
        self.storages = StoragesResource(self)
        self.tags = TagsResource(self)
        self.teams = TeamsResource(self)
        self.tissues = TissuesResource(self)
        self.units = UnitsResource(self)
        self.vectors = VectorsResource(self)
        self.viruses = VirusesResource(self)
        self.visualizations = VisualizationsResource(self)
        self.webhooks = WebhooksResource(self)
        self.workflows = WorkflowsResource(self)
        self.worms = WormsResource(self)
        self.yeasts = YeastsResource(self)
        
        # Initialize maintenance system resources
        self.maintenance_events = MaintenanceEventsResource(self)
        self.maintenance_templates = MaintenanceTemplatesResource(self)
        self.maintenance_types = MaintenanceTypesResource(self)
        self.maintenances = MaintenancesResource(self)
        
        # Initialize rodent management resources
        self.rodent_cages = RodentCagesResource(self)
        self.rodent_specimens = RodentSpecimensResource(self)
        self.rodent_strains = RodentStrainsResource(self)
        
        # Initialize legacy/additional resources
        self.alignments = AlignmentsResource(self)
        self.figures = FiguresResource(self)
        self.lineitems = LineitemsResource(self)
        self.members = MembersResource(self)
        self.messages = MessagesResource(self)
        self.orders = OrdersResource(self)
        self.organisms = OrganismsResource(self)
        self.recipes = RecipesResource(self)
        self.specimen_treatments = SpecimenTreatmentsResource(self)
        self.whiteboard_posts = WhiteboardPostsResource(self)
        self.zebrafish = ZebrafishResource(self)

        # Initialize new API resources (v6.12+)
        self.collections = CollectionsResource(self)
        self.collection_items = CollectionItemsResource(self)
        self.elements = ElementsResource(self)
        self.measurements = MeasurementsResource(self)
        self.pool_events = PoolEventsResource(self)
        self.sections = SectionsResource(self)
        self.shopping_lists = ShoppingListsResource(self)
    
    def _make_request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Dict[str, Any]] = None,
        json: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None
    ) -> requests.Response:
        """Make an authenticated HTTP request."""
        url = urljoin(f"{self.base_url}/", endpoint.lstrip('/'))
        
        # Prepare headers
        request_headers = {'Content-Type': 'application/json'}
        if headers:
            request_headers.update(headers)
        
        # Add token to params if not in headers
        if params is None:
            params = {}
        if 'token' not in params and 'Authorization' not in request_headers:
            params['token'] = self.auth.get_token()
        
        try:
            response = requests.request(
                method=method,
                url=url,
                params=params,
                data=data,
                json=json,
                headers=request_headers,
                timeout=self.timeout
            )
            
            # Handle specific HTTP status codes
            if response.status_code == 401:
                # Try re-authentication once
                self.auth.clear_token()
                params['token'] = self.auth.get_token()
                response = requests.request(
                    method=method,
                    url=url,
                    params=params,
                    data=data,
                    json=json,
                    headers=request_headers,
                    timeout=self.timeout
                )
            
            if response.status_code == 404:
                raise NotFoundError("Resource not found", response.status_code, response)
            elif response.status_code == 422:
                raise ValidationError("Invalid request", response.status_code, response)
            elif response.status_code == 429:
                raise RateLimitError("Rate limit exceeded", response.status_code, response)
            elif not response.ok:
                raise APIError(f"API request failed: {response.status_code}", response.status_code, response)
            
            return response
            
        except requests.RequestException as e:
            raise APIError(f"Request failed: {str(e)}")
    
    def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a GET request."""
        return self._make_request('GET', endpoint, params=params)
    
    def post(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a POST request."""
        return self._make_request('POST', endpoint, params=params, json=json)
    
    def put(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a PUT request."""
        return self._make_request('PUT', endpoint, params=params, json=json)
    
    def patch(self, endpoint: str, json: Optional[Dict[str, Any]] = None, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a PATCH request."""
        return self._make_request('PATCH', endpoint, params=params, json=json)
    
    def delete(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> requests.Response:
        """Make a DELETE request."""
        return self._make_request('DELETE', endpoint, params=params)