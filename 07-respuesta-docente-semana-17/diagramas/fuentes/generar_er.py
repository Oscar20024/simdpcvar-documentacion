T = {  # tabla: (módulo, nº campos, [(campo, tabla_destino)])
 'users':('cuentas',14,[]),
 'user_roles':('cuentas',3,[('user','users')]),
 'devices':('cuentas',10,[('user','users'),('revoked_by','users')]),
 'password_reset_requests':('cuentas',6,[('user','users'),('handled_by','users')]),
 'audit_events':('auditoria',8,[('user','users')]),
 'field_lots':('campo',5,[]),
 'field_rows':('campo',6,[('lot','field_lots')]),
 'field_segments':('campo',7,[('row','field_rows')]),
 'markers':('campo',9,[('row','field_rows'),('segment','field_segments')]),
 'points_of_interest':('campo',8,[('created_by','users')]),
 'quality_profiles':('campo',3,[]),
 'monitoring_sessions':('monitoreo',14,[('operator','users'),('controller_device','devices')]),
 'session_devices':('monitoreo',10,[('session','monitoring_sessions'),('device','devices'),('user','users')]),
 'monitoring_passes':('monitoreo',17,[('session','monitoring_sessions'),('lot','field_lots'),('row','field_rows'),('start_marker','markers'),('end_marker','markers')]),
 'marker_changes':('monitoreo',9,[('monitoring_pass','monitoring_passes'),('marker','markers'),('segment','field_segments')]),
 'capture_sequences':('monitoreo',18,[('monitoring_pass','monitoring_passes'),('session','monitoring_sessions'),('segment','field_segments'),('marker','markers')]),
 'incidents':('monitoreo',12,[('session','monitoring_sessions'),('monitoring_pass','monitoring_passes'),('sequence','capture_sequences')]),
 'captures':('evidencias',28,[('sequence','capture_sequences'),('session','monitoring_sessions'),('monitoring_pass','monitoring_passes'),('device','devices'),('camera_user','users'),('operator_user','users'),('replaces_capture','captures'),('trashed_by','users')]),
 'quality_results':('evidencias',6,[('capture','captures')]),
 'deleted_captures':('evidencias',8,[('deleted_by','users')]),
 'deleted_sessions':('evidencias',3,[('deleted_by','users')]),
 'model_configs':('ia',17,[]),
 'ai_tasks':('ia',17,[('capture','captures'),('model_config','model_configs')]),
 'detections':('ia',8,[('task','ai_tasks')]),
 'review_cases':('revision',24,[('capture','captures'),('ai_task','ai_tasks'),('session','monitoring_sessions'),('monitoring_pass','monitoring_passes'),('sequence','capture_sequences'),('lot','field_lots'),('row','field_rows'),('segment','field_segments'),('marker','markers'),('decided_by','users')]),
 'human_reviews':('revision',12,[('case','review_cases'),('ai_task','ai_tasks'),('reviewer','users'),('supersedes','human_reviews')]),
 'notification_recipients':('notificaciones',9,[('user','users'),('lots (M:N)','field_lots')]),
 'notifications':('notificaciones',18,[('case','review_cases'),('review','human_reviews'),('recipient','notification_recipients')]),
}
COL = {'cuentas':('#fff7e6','#c58a1b','Cuentas y seguridad'),'auditoria':('#f2f2f2','#777777','Auditoría'),
       'campo':('#eef6ec','#6a9a5b','Catálogos del fundo'),'monitoreo':('#eaf1fb','#4a74b0','Monitoreo en campo'),
       'evidencias':('#e8f6f7','#3c8f96','Fotos (evidencias)'),'ia':('#f6f0fb','#7b5aa6','Inteligencia artificial'),
       'revision':('#fdf0ee','#b0584a','Revisión humana'),'notificaciones':('#fbf6e3','#a08a2a','Avisos por Telegram')}
L=['digraph ER {','graph [rankdir=LR, fontname="Liberation Sans", fontsize=24, labelloc=t, label="Modelo entidad-relación del esquema real (28 tablas del dominio · Django 5.2 sobre Supabase PostgreSQL 17)\\nPata de gallo = lado «muchos». «→ users (n)»: n referencias a la tabla de usuarios (no se dibujan para que se lea)\\n ", nodesep=0.25, ranksep=0.9, pad=0.3, splines=true, concentrate=false];',
   'node [fontname="Liberation Sans", fontsize=13, shape=box, style="rounded,filled", fillcolor="#ffffff", color="#555555", margin="0.15,0.08"];',
   'edge [fontname="Liberation Sans", fontsize=10, color="#666666", arrowhead=none, arrowtail=crow, dir=back, penwidth=1.0];']
for mod,(f,c,t) in COL.items():
    L.append(f'subgraph cluster_{mod} {{ label="{t}"; style="rounded,filled"; fillcolor="{f}"; color="{c}"; fontsize=16; labeljust=l;')
    for tab,(m,n,_) in T.items():
        if m==mod:
            pen = 2.2 if tab in ('users','captures','review_cases','monitoring_sessions') else 1.2
            u = sum(1 for _,d in T[tab][2] if d=='users')
            extra = f'\\n→ users ({u})' if u and tab!='users' else ''
            L.append(f'  "{tab}" [label="{tab}\\n{n} campos{extra}", penwidth={pen}];')
    L.append('}')
RAPIDO={('review_cases','session'),('review_cases','monitoring_pass'),('review_cases','sequence'),('review_cases','lot'),('review_cases','row'),('review_cases','segment'),('review_cases','marker'),('captures','session'),('captures','monitoring_pass'),('capture_sequences','session'),('incidents','session'),('incidents','monitoring_pass'),('monitoring_passes','lot'),('marker_changes','segment'),('human_reviews','ai_task')}
for tab,(m,n,fks) in T.items():
    for campo,dest in fks:
        if dest=='users' or (tab,campo) in RAPIDO: continue
        L.append(f'"{dest}" -> "{tab}" [label="{campo}"];')
L.append('}')
open('er.dot','w').write('\n'.join(L))
