from CompressedQueue import CompressedQueue
from config.db import select, select_one, execute
import type_convert

class Calc:
    def __init__(self, year, month):
        self.year = type_convert.to_int(year)
        self.month = type_convert.to_int(month)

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
        if not len(select(
                    "SELECT * FROM cost_records WHERE (category = '直接材料費（受入）' OR category = '直接材料費（払出）') AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
                    (pre_year, pre_month)  
                )) == 0:
            pre_calc = Calc(pre_year, pre_month)
            pre_result = pre_calc.calculate_unit_price()
            start_quantity = pre_result.final_quantity
            fifo_start_amount = pre_result.fifo_inventory_amount
            moving_average_start_amount = pre_result.moving_average_amount

            fifo_start_unit_price = fifo_start_amount / start_quantity
            moving_average_start_unit_price = moving_average_start_amount / start_quantity

        # 数量計算
        received_quantity = select_one(
            "SELECT COALESCE(SUM(quantity), 0) AS total_quantity FROM cost_records WHERE category = '直接材料費（受入）' AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
            (self.year, self.month)
        )
        issued_quantity = select_one(
            "SELECT COALESCE(SUM(quantity), 0) AS total_quantity FROM cost_records WHERE category = '直接材料費（払出）' AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
            (self.year, self.month)
        )

        final_quantity = (
            start_quantity
            + received_quantity["total_quantity"]
            - issued_quantity["total_quantity"]
        )

        total_received_amount = select_one(
            "SELECT COALESCE(SUM(amount), 0) AS total_amount FROM cost_records WHERE category = '直接材料費（払出）' AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
            (self.year, self.month)
        )

        # 今月のデータを取得
        current_rows = select(
                    "SELECT * FROM cost_records WHERE (category = '直接材料費（受入）' OR category = '直接材料費（払出）') AND strftime('%Y', datetime) = ? AND strftime('%m', datetime) = ?",
                    (self.year, self.month)  
                )
        
    
        # 先入先出法
        fifo_cost = 0
        fifo_calc_queue = CompressedQueue()
        for i in range(start_quantity):
            fifo_calc_queue.push(fifo_start_unit_price)
        for row in current_rows:
            if row.category == "直接材料費（受入）":
                for i in range(row.quantity):
                    fifo_calc_queue.push(row.unit_price,)
            elif row.category == "直接材料費（払出）":
                for i in range(row.quantity):
                    fifo_cost += fifo_calc_queue.pop()

        fifo_inventory_amount = fifo_start_amount + total_received_amount["total_amount"] - fifo_cost
                
        # 移動平均法
        moving_average_cost = 0
        amount_total = moving_average_start_amount
        quantity_total = start_quantity
        for row in current_rows:
            if row.category == "直接材料費（受入）":
                amount_total += row.amount
                quantity_total += row.quantity
            elif row.category == "直接材料費（払出）":
                moving_average_cost += (amount_total / quantity_total) * row.quantity
                amount_total -= (amount_total / quantity_total) * row.quantity
                quantity_total -= row.quantity

        moving_average_amount = moving_average_start_amount + total_received_amount["total_amount"] - moving_average_cost


        # ヒント
        return {
            "fifo_cost": fifo_cost,
            "fifo_inventory": fifo_inventory_amount,
            "moving_average_cost": moving_average_cost,
            "moving_average_inventory": moving_average_amount,
            "quantity": final_quantity
        }
        # return None # 実装後この行をコメントアウト



