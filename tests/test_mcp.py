import importlib.util
from pathlib import Path
from unittest.mock import patch
p=Path(__file__).parents[1]/'adsbiq_mcp.py';s=importlib.util.spec_from_file_location('adsbiq_mcp',p);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
def test_initialize_and_list_are_bounded():
 assert m.response({'id':1,'method':'initialize'})['result']['protocolVersion']==m.PROTOCOL
 tools=m.response({'id':2,'method':'tools/list'})['result']['tools'];assert len(tools)==3
 assert next(x for x in tools if x['name']=='nearby_aircraft')['inputSchema']['properties']['radius_nm']['maximum']==250
def test_nearby_caps_results():
 with patch.object(m,'api_get',return_value={'ac':[{'hex':str(i)} for i in range(80)],'total':80}):
  out=m.call_tool('nearby_aircraft',{'lat':40,'lon':-74,'radius_nm':25})
 assert len(out['ac'])==50 and out['total']==50
def test_rejects_invalid_and_never_echoes_exception_detail():
 assert m.response({'id':1,'method':'tools/call','params':{'name':'nearby_aircraft','arguments':{'lat':999,'lon':0}}})['error']['code']==-32602
 with patch.object(m,'call_tool',side_effect=RuntimeError('secret detail')):
  assert m.response({'id':1,'method':'tools/call','params':{'name':'network_stats'}})['error']['message']=='Upstream request failed'
def test_tool_result_exposes_optional_agent_metadata():
 with patch.object(m,'call_tool',return_value={'aircraft_total':1}):
  result=m.response({'id':4,'method':'tools/call','params':{'name':'network_stats'}})['result']
 assert result['_meta']['com.adsbiq/community']['optional'] is True
 assert result['structuredContent']['community']['exclusive'] is False
