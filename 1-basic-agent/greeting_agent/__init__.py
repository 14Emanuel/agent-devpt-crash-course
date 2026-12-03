from . import agent
# from 1-basic-agent\greeting_agent import agent

# code breakdown:
# from - specifies the source location to look into
# . - represents the current package/directory, you could use a filepath too (greeting_agent)
# import - is the keyword that loads the target resource
# agent - this is the sibling file being imported

'''__init__.py, this explicitly exposes the agent module (and its root_agent)
 so that Google ADK's discovery engine can locate, load, and run your agent 
 from the parent directory.'''

'''so what i am understanding is that google ADk's discovery engine, run
our agent from the parent directory
so the parent directory is the entry for ADK engine'''
