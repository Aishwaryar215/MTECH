import streamlit as st
import base64
from io import BytesIO
import pandas as pd

def create_simple_diagram(diagram_type, title, data=None):
    """Create simple text-based diagrams for visualization"""
    
    if diagram_type == "architecture":
        return f"""
## {title}

```
┌─────────────────┐    ┌─────────────────┐
│   Frontend UI   │────│  API Gateway    │
│                 │    │                 │
└─────────────────┘    └─────────────────┘
                                │
                       ┌─────────────────┐
                       │  Core Services  │
                       │                 │
                       └─────────────────┘
                                │
                       ┌─────────────────┐
                       │   Database      │
                       │                 │
                       └─────────────────┘
```
        """
    
    elif diagram_type == "flowchart":
        return f"""
## {title}

```
Start
  │
  ▼
┌─────────────────┐
│  Input Data     │
│                 │
└─────────────────┘
  │
  ▼
┌─────────────────┐
│  Process Data   │
│                 │
└─────────────────┘
  │
  ▼
┌─────────────────┐
│  Generate       │
│  Output         │
└─────────────────┘
  │
  ▼
End
```
        """
    
    elif diagram_type == "database":
        return f"""
## {title}

```
┌─────────────────┐
│      USERS      │
├─────────────────┤
│ id (PK)         │
│ email           │
│ name            │
│ created_at      │
└─────────────────┘
         │
         │ 1:N
         ▼
┌─────────────────┐
│    PROJECTS     │
├─────────────────┤
│ id (PK)         │
│ title           │
│ user_id (FK)    │
│ created_at      │
└─────────────────┘
```
        """
    
    elif diagram_type == "timeline":
        return f"""
## {title}

```
Phase 1: Planning    [████████████████████████████████████████████████░░] 4 weeks
Phase 2: Development [████████████████████████████████████████████░░░░░░] 12 weeks  
Phase 3: Testing     [██████████████████████████████░░░░░░░░░░░░░░░░░░░░] 6 weeks
Phase 4: Deployment  [██████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 2 weeks
```
        """
    
    else:
        return f"## {title}\n\n*Diagram visualization for {diagram_type}*"

def create_comparison_charts():
    """Create sample comparison data"""
    timeline_data = pd.DataFrame({
        'Project Type': ['AI Research App', 'Web Platform', 'Mobile App', 'Data Pipeline'],
        'Planning (weeks)': [2, 4, 3, 2],
        'Development (weeks)': [8, 16, 12, 6],
        'Testing (weeks)': [3, 4, 4, 2],
        'Deployment (weeks)': [1, 2, 2, 1]
    })
    
    tech_data = pd.DataFrame({
        'Technology': ['Python', 'JavaScript', 'React', 'Node.js', 'PostgreSQL', 'Docker'],
        'Usage %': [78, 85, 65, 58, 45, 62],
        'Category': ['Backend', 'Frontend', 'Frontend', 'Backend', 'Database', 'DevOps']
    })
    
    return timeline_data, tech_data

def display_comparison_table(data, title):
    """Display comparison data as a styled table"""
    st.markdown(f"### {title}")
    st.dataframe(
        data,
        use_container_width=True,
        hide_index=True
    )

def enhance_blueprint_with_diagrams(blueprint_text):
    """Enhance blueprint text with visual diagrams"""
    
    # Replace Mermaid blocks with simple ASCII diagrams
    enhanced_text = blueprint_text
    
    # Look for architecture sections and add diagrams
    if "Software Architecture" in enhanced_text:
        arch_diagram = create_simple_diagram("architecture", "System Architecture")
        enhanced_text = enhanced_text.replace(
            "## 4. Software Architecture",
            f"## 4. Software Architecture\n\n{arch_diagram}"
        )
    
    # Look for implementation sections and add flowcharts
    if "Implementation Plan" in enhanced_text:
        flow_diagram = create_simple_diagram("flowchart", "Implementation Flow")
        enhanced_text = enhanced_text.replace(
            "## 2. Implementation Plan",
            f"## 2. Implementation Plan\n\n{flow_diagram}"
        )
    
    # Look for database sections and add ER diagrams
    if "Database Design" in enhanced_text:
        db_diagram = create_simple_diagram("database", "Database Schema")
        enhanced_text = enhanced_text.replace(
            "## 6. Database Design",
            f"## 6. Database Design\n\n{db_diagram}"
        )
    
    # Look for roadmap sections and add timeline
    if "Development Roadmap" in enhanced_text:
        timeline_diagram = create_simple_diagram("timeline", "Development Timeline")
        enhanced_text = enhanced_text.replace(
            "## 7. Development Roadmap",
            f"## 7. Development Roadmap\n\n{timeline_diagram}"
        )
    
    return enhanced_text