import json

def analyzePreset(filePath):
    print(f"---Analyzing: {filePath} ---")
    try:
        with open(filePath, 'r', encoding='utf-8') as f:
            outerData = json.load(f)

        if 'content' not in outerData:
            print("Error: Unknown file format (missing 'content' field).")
            return
        
        innerContent = json.loads(outerData['content'])

        if 'data' in innerContent and 'Patch' in innerContent['data']:
            patchData = innerContent['data']['Patch']
            blockOrder = patchData.get('childorder', [])
            blockDetails = patchData.get('children', {})
            print(f"Preset Author: {outerData.get('author', 'Unknown')}")
            print(f"Blocks found ({len(blockOrder)}):")
        
        for blockName in blockOrder:
            if blockName in blockDetails:
                detail = blockDetails[blockName]
                modelType = "N/A"
                status = "On"

                if 'children' in detail and 'On' in detail['children']:
                         isActive = detail['children']['On'].get('state', True)
                         status = "On" if isActive else "Off"
                
                if 'children' in detail and 'Type' in detail['children']:
                        modelType = detail['children']['Type'].get('string', 'N/A')
                
                print(f"  [BLOCK] {blockName:<15} | Model: {modelType:<25} | Status: {status}")
            
        else:
             print("Structure 'Patch' not found inside inner JSON.")
            
    except json.JSONDecodeError:
        print("Error: The file is not a valid JSON.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
    print("\n")

analyzePreset('Slipknot_Heavy_Rig.rig')