import flet as ft
import datetime
import calendar
from calendar import HTMLCalendar
from dateutil import relativedelta

class FletCalendar:
    def __init__(self, page):
        self.page = page
        self.get_current_date()
        self.set_theme()

        # Create calendar container
        self.calendar_container = ft.Container(
            width=355, height=330,
            padding=ft.padding.all(2),
            border=ft.border.all(2, self.border_color),
            border_radius=ft.border_radius.all(10),
            alignment=ft.alignment.top_center
        )

        self.output = ft.Text()
        
    def set_current_date(self):
        '''Set the calendar to the current date.'''
        today = datetime.datetime.today()
        self.current_month = today.month
        self.current_day   = today.day
        self.current_year  = today.year 
        self.build()
        self.calendar_container.update()

    def get_current_date(self):
        '''Get the initial current date'''
        today = datetime.datetime.today()
        self.current_month = today.month
        self.current_day = today.day
        self.current_year = today.year


    def get_calendar(self):
        '''Get the calendar from the calendar module.'''
        cal = HTMLCalendar()
        return cal.monthdayscalendar(self.current_year, self.current_month)
    
    def get_next(self, e):
        '''Move to the next month.'''
        current = datetime.date(self.current_year, self.current_month, self.current_day) 
        add_month = relativedelta.relativedelta(months=1)
        next_month = current + add_month
        
        self.current_year = next_month.year
        self.current_month = next_month.month
        self.current_day = next_month.day
        self.build()
        self.calendar_container.update()
    
    def get_prev(self, e):
        '''Move to the previous month.'''
        current = datetime.date(self.current_year, self.current_month, self.current_day) 
        add_month = relativedelta.relativedelta(months=1)
        next_month = current - add_month
        self.current_year = next_month.year
        self.current_month = next_month.month
        self.current_day = next_month.day
        self.build()
        self.calendar_container.update()


    def set_theme(self):
        '''Set the theme colors.'''
        self.border_color = ft.colors.PINK_700
        self.text_color = ft.colors.PINK_50
        self.current_day_color = ft.colors.PINK_700

    def selected_date(self, e: ft.DragTargetEvent):
        '''User selected a date, show confirmation popup.'''
        day_data = e.control.data
        print("User selected a date, show confirmation popup.")
        print(day_data)

        # Creating and displaying the pop-up message
        tiffin_popup = ft.AlertDialog(
            title=ft.Text("Tiffin Added"),
            content=ft.Text(f"Your tiffin has been added to "),
            actions=[
                ft.TextButton("OK", on_click=lambda e: self.page.dialog.close())
            ]
        )
        self.page.dialog = tiffin_popup
        tiffin_popup.open = True
        self.page.update()

    def selected_date_event(self,e):
        print("drop down clicked ")

    def cal_build(self):
        current_calendar = self.get_calendar()

        # Date Header
        str_date = f'{calendar.month_name[self.current_month]} {self.current_year}'
        date_display = ft.Text(str_date, size=20, color=self.text_color, expand=1, text_align=ft.TextAlign.CENTER)

        next_button = ft.IconButton(icon=ft.icons.CHEVRON_RIGHT, on_click=self.get_next, icon_size=20)
        prev_button = ft.IconButton(icon=ft.icons.CHEVRON_LEFT, on_click=self.get_prev, icon_size=20)

        # Day Names Row
        weekday_row = ft.Row(
            controls=[ft.Container(
                content=ft.Text(day, weight=ft.FontWeight.BOLD, size=12),
                alignment=ft.alignment.center,
                expand=1,
                height=30
            ) for day in ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            spacing=2
        )

        # Calendar Days Grid
        calendar_rows = []
        for week in current_calendar:
            week_row = ft.Row(alignment=ft.MainAxisAlignment.SPACE_BETWEEN, spacing=2)
            for idx, day in enumerate(week):
                if day > 0:
                    is_today = (day == self.current_day and self.current_month == datetime.date.today().month and self.current_year == datetime.date.today().year)

                    # DragTarget to allow dropping the draggable item onto a date
                    day_cell = ft.Container(
                        content=ft.DragTarget(
                            group="color",  # Ensure same group as Draggable
                            content=ft.Text(f"{day:02}", size=12, weight=ft.FontWeight.BOLD if is_today else ft.FontWeight.NORMAL),
                            on_accept=self.selected_date,  # Call selected_date when item is dropped
                            on_will_accept = self.selected_date_event,
                        ),
                        data=(self.current_month, day, self.current_year),  # Store the date info in `data`
                        bgcolor=self.current_day_color if is_today else ft.colors.TRANSPARENT,
                        border_radius=ft.border_radius.all(6),
                        height=40,
                        expand=1,
                        alignment=ft.alignment.center
                    )
                else:
                    day_cell = ft.Container(height=40, expand=1)
                week_row.controls.append(day_cell)
            calendar_rows.append(week_row)

        # Combine all parts into the main container
        calendar_column = ft.Column(
            controls=[
                ft.Row([prev_button, date_display, next_button], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ft.Divider(height=1, thickness=2.0, color=self.border_color),
                weekday_row,
                *calendar_rows
            ],
            spacing=6,
            expand=True
        )

        # Update the main calendar container
        self.calendar_container.content = calendar_column
        self.calendar_container.expand = True
        self.calendar_container.padding = ft.padding.all(10)
        self.calendar_container.border_radius = ft.border_radius.all(12)

        return self.calendar_container

    def __del__(self):
        print("flet calendar destroyed")


class HomeScreen:
    def __init__(self, Page):
        self.page = Page
        
        # Calendar
        self.tiffin_calender = FletCalendar(self.page)
        cal = self.tiffin_calender.cal_build()

        # Draggable tiffin button
        bottom_container = ft.Container(
            content=ft.Row([
                ft.Draggable(
                    group="color",  # Same group as the DragTarget in FletCalendar
                    content=ft.Container(
                        image=ft.DecorationImage(src=r"C:\Users\Admin\Downloads\lunch-box.png"),
                        width=50,
                        height=50,
                        alignment=ft.Alignment(0.0, 1.0),
                        border_radius=5,
                    ),
                    content_feedback=ft.Container(
                        image=ft.DecorationImage(src=r"C:\Users\Admin\Downloads\lunch-box.png"),
                        width=50,
                        height=50,
                        border_radius=3,
                    ),
                ),
            ])
        )

        # Add everything to the page
        self.page.add(
            bottom_container,
            cal,
        )
        self.page.update()

# Main function to start the app
def main(page: ft.Page):
    screen1 = HomeScreen(page)

# Run the app
if __name__ == "__main__":
    ft.app(target=main)