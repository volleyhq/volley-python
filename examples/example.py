"""Example usage of the Volley Python SDK."""

import os
from volley import VolleyClient
from volley.models import (
    CreateOrganizationRequest,
    CreateProjectRequest,
    CreateSourceRequest,
    ReplayEventRequest,
)

def main():
    # Get API token from environment variable
    api_token = os.getenv("VOLLEY_API_TOKEN")
    if not api_token:
        print("VOLLEY_API_TOKEN environment variable is required")
        return

    # Create a client
    client = VolleyClient(api_token)

    try:
        # Example 1: List organizations
        print("=== Listing Organizations ===")
        orgs = client.organizations.list()
        if not orgs:
            print("  No organizations found")
            return

        for org in orgs:
            print(f"  - {org.name} (ID: {org.id}, Role: {org.role})")

        # Example 2: Set organization context
        org_id = orgs[0].id
        client.set_organization_id(org_id)
        print(f"\n=== Using Organization: {orgs[0].name} (ID: {org_id}) ===")

        # Example 3: List projects
        print("\n=== Listing Projects ===")
        projects = client.projects.list()
        if not projects:
            print("  No projects found")
            return

        for project in projects:
            default_str = ", Default" if project.is_default else ""
            print(f"  - {project.name} (ID: {project.id}{default_str})")

        # Example 4: List sources for first project
        project_id = projects[0].id
        print(f"\n=== Listing Sources for Project: {projects[0].name} (ID: {project_id}) ===")
        sources = client.sources.list(project_id)
        if not sources:
            print("  No sources found")
        else:
            for source in sources:
                print(f"  - {source.slug} (ID: {source.id}, Ingestion ID: {source.ingestion_id})")

        # Example 5: List events (if any)
        print(f"\n=== Listing Recent Events for Project: {projects[0].name} ===")
        events_response = client.events.list(project_id, limit=10)
        print(f"Total events: {events_response.total}")
        for i, event in enumerate(events_response.requests[:5]):
            print(f"  - Event ID: {event.event_id}, Status: {event.status}")

    except Exception as e:
        print(f"Error: {e}")
        if hasattr(e, "status_code"):
            print(f"Status Code: {e.status_code}")

if __name__ == "__main__":
    main()

