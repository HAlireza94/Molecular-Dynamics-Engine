import numpy as np
import plotly.express as px
import plotly.graph_objects as go

def IV(positions,Lx,Ly,Lz):
    
    fig = px.scatter_3d(
    x=positions[:, 0],
    y=positions[:, 1],
    z=positions[:, 2]
    )
    def add_box_edges(fig, Lx, Ly, Lz, width=3):
        corners = np.array([
            [0,0,0],[Lx,0,0],[Lx,Ly,0],[0,Ly,0],
            [0,0,Lz],[Lx,0,Lz],[Lx,Ly,Lz],[0,Ly,Lz]
        ])
        edges = [(0,1),(1,2),(2,3),(3,0),(4,5),(5,6),(6,7),(7,4),(0,4),(1,5),(2,6),(3,7)]
        x=y=z=[]
        x=[]; y=[]; z=[]
        for a,b in edges:
            x += [corners[a,0], corners[b,0], None]
            y += [corners[a,1], corners[b,1], None]
            z += [corners[a,2], corners[b,2], None]
        fig.add_trace(go.Scatter3d(x=x, y=y, z=z, mode='lines',
                                   line=dict(width=width),
                                   showlegend=False, hoverinfo='skip'))
        return fig

    fig.update_layout(
        scene=dict(
        xaxis=dict(range=[0, Lx], visible=False),
        yaxis=dict(range=[0, Ly], visible=False),
        zaxis=dict(range=[0, Lz], visible=False),
        camera=dict(projection=dict(type='orthographic')),
        aspectmode="cube"
        ),
        margin=dict(l=0, r=0, t=0, b=0)
    )

    add_box_edges(fig, Lx, Ly, Lz, width=3)

    return fig
