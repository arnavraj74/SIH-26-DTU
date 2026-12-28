import os
schemas = ['cameras', 'zones', 'events', 'incidents', 'alerts']
refs = ['camera', 'zone', 'event', 'incident', 'alert']

for schema, ref in zip(schemas, refs):
    with open(f'contracts/openapi/{schema}.yaml', 'w') as f:
        f.write(f'''paths:
  /api/v1/{schema}:
    get:
      summary: List {schema}
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '../schemas/{ref}.json'
''')

with open('contracts/openapi/services.yaml', 'w') as f:
    f.write('''paths:
  /api/v1/health:
    get:
      summary: Service health
      responses:
        '200':
          description: OK
          content:
            application/json:
              schema:
                type: array
                items:
                  $ref: '../schemas/health_status.json'
''')
