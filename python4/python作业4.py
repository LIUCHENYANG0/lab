
from itertools import combinations  # 导入 combinations，用于从物品中选出所有不重复的组合

items = [
    ("r", 3, 25, "步枪"),   
    ("p", 2, 15, "手枪"),  
    ("a", 2, 15, "弹药"),  
    ("m", 2, 20, "医疗包"), 
    ("i", 1, 5,  "吸入器"), 
    ("k", 1, 15, "刀"),    
    ("x", 3, 20, "斧头"),  
    ("t", 1, 25, "护身符"),
    ("f", 1, 15, "Flask"), 
    ("d", 1, 10, "解药"), 
    ("s", 2, 20, "食品"),  
    ("c", 2, 20, "弩"),   
]

CAP = 9            
START = 10       
DISEASE = None    

required = {"asthma": "i", "paranoid": "d"}


def is_feasible(comb):

    cells = sum(item[1] for item in comb)       
    if cells > CAP:                            
        return False                            
    if DISEASE is not None:                     
        need = required[DISEASE]                 
        has = any(item[0] == need for item in comb)  # 检查组合里是否带了这件必带物品
        if not has:                               
            return False                         
    return True                                 


def pack_to_grid(comb):
  
    grid = [["" for _ in range(3)] for _ in range(3)]  
    idx = 0                                         
    for code, size, _, _ in comb:                    # 遍历组合里的每一件物品
        for _ in range(size):                        # 这件物品占几格，就重复填几次
            row = idx // 3                           
            col = idx % 3                         
            grid[row][col] = code                   
            idx += 1                                 
    return grid                                     


best_total = -1     # 记录当前最高总分，表示还没找到）
best_comb = None    
all_solutions = []   

for n in range(1, len(items) + 1):                 
    for comb in combinations(items, n):             # 从物品中选出所有 n 件物品的组合
        if not is_feasible(comb):                   
            continue                                
        cells = sum(item[1] for item in comb)       
        value = sum(item[2] for item in comb)       
        total = START + value                        
        if total > 0:                              
            all_solutions.append((comb, cells, total))  # 把合法组合存入列表
            if total > best_total:                   
                best_total = total                   
                best_comb = comb                     

print("==== 最优组合====")
print("合法组合总数：", len(all_solutions))        
print("最高生存总分：", best_total)                
print("选中的物品：")
for code, size, value, name in best_comb:          # 遍历最优组合里的每件物品
    print(f"  {code} — {name}：占 {size} 格，给 {value} 点")  

print("\n 库存二维网格：")
grid = pack_to_grid(best_comb)        # 把最优组合展开成 3×3 网格
for row in grid:                       # 逐行读取网格
    print(row)                        


print("\n==== 附加任务：最多 7 格 ====")
solutions_7 = []                       
for n in range(1, len(items) + 1):   
    for comb in combinations(items, n):  
        cells = sum(item[1] for item in comb)  
        if cells > 7:                          
            continue                           
        if DISEASE is not None:                
            need = required[DISEASE]
            if not any(item[0] == need for item in comb):
                continue
        value = sum(item[2] for item in comb)  # 计算物品生存点总和
        total = START + value                  
        if total > 0:                         
            solutions_7.append((comb, cells, total))  

print("7 格内总分>0 的组合数量：", len(solutions_7))