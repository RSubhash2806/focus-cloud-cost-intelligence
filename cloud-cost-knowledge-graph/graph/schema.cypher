// Neo4j schema for cloud cost knowledge graph

// Create Service node type
CREATE CONSTRAINT ON (s:Service) ASSERT s.id IS UNIQUE;

// Create Resource node type
CREATE CONSTRAINT ON (r:Resource) ASSERT r.id IS UNIQUE;

// Create Account node type
CREATE CONSTRAINT ON (a:Account) ASSERT a.id IS UNIQUE;

// Create Region node type
CREATE CONSTRAINT ON (rg:Region) ASSERT rg.name IS UNIQUE;

// Create Cost node type
CREATE CONSTRAINT ON (c:Cost) ASSERT c.id IS UNIQUE;

// Create indexes for performance
CREATE INDEX ON :Service(name);
CREATE INDEX ON :Resource(type);
CREATE INDEX ON :Account(provider);
CREATE INDEX ON :Cost(date);
