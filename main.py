from typing import List, Tuple, Dict
import json


def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:

    area_panel = panel_width * panel_height
    area_roof = roof_width * roof_height
    total_panels = 0

    if((panel_width <= roof_width and panel_height <= roof_height or (panel_height <= roof_width and panel_width <= roof_height))):
        total_panels = area_roof // area_panel
    return total_panels

def calculate_panels_triangle(panel_width: int, panel_height: int, 
                    roof_base: int, roof_height: int) -> int:

    area_panel = panel_width * panel_height
    area_roof = (roof_base * roof_height) // 2
    total_panels = 0

    if((panel_width <= roof_base and panel_height <= roof_height) or (panel_height <= roof_base and panel_width <= roof_height)):
        total_panels = area_roof // area_panel

    return total_panels

# Tests caso base
def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")

# Tests caso triángulo
def run_tests_triangle() -> None:
    with open('test_cases_triangle.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_b": test["roofB"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests, caso triángulo:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels_triangle(
            test["panel_w"], test["panel_h"], 
            test["roof_b"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_b']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")

def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests_triangle()
    run_tests()


if __name__ == "__main__":
    main()
