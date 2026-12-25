from config.db import select, select_one, execute

class Calc:
    def __init__(self, year, month):
        self.year = year
        self.month = month

    def calculate_unit_price(self):
        # TODO: 払い出し単価計算のロジックを実装する
        
        # 前月繰越
        start_quantity = 0
        fifo_start_unit_price = 0
        fifo_start_amount = 0
        moving_average_start_unit_price = 0
        moving_average_start_amount = 0
                


        pre_year = self.year - 1 if self.month == 1 else self.year
        pre_month = 12 if self.month == 1 else self.month - 1
        if not (select(
                    "SELECT * FROM cost_records WHERE (category = '直接材料費（受入）' OR category = '直接材料費（払出）') AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
                    (pre_year, pre_month)  
                ) is None):
            pre_calc = Calc(pre_year, pre_month)
            pre_result = pre_calc.calculate_unit_price()
            start_quantity = pre_result.final_quantity
            fifo_start_amount = pre_result.fifo_inventory_amount
            moving_average_start_amount = pre_result.moving_average_amount

            fifo_start_unit_price = fifo_start_amount / start_quantity
            moving_average_start_unit_price = moving_average_start_amount / start_quantity

        # 数量計算
        final_quantity = start_quantity + select_one(
                    "SELECT SUM(quantity) as total_quantity FROM cost_records WHERE (category = '直接材料費（受入）'  AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?"
                        (self.year, self.month)
                    ) - select_one(
                    "SELECT SUM(quantity) as total_quantity FROM cost_records WHERE (category = '直接材料費（払出）'  AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?"
                        (self.year, self.month)
                    )        

        # 今月のデータを取得
        current_rows = select(
                    "SELECT * FROM cost_records WHERE (category = '直接材料費（受入）' OR category = '直接材料費（払出）') AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
                    (self.year, self.month)  
                )
    
        # 先入先出法
        


        # 移動平均法



        # ヒント
        # return {
        #     "fifo_cost": fifo_cost,
        #     "fifo_inventory": fifo_inventory_amount,
        #     "moving_average_cost": moving_average_cost,
        #     "moving_average_inventory": moving_average_amount
        #     "quantity": final_quantity
        # }
        return None # 実装後この行をコメントアウト



