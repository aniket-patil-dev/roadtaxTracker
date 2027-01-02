import datetime as dt
import uuid
from pathlib import Path

from peewee import (
    BooleanField,
    CharField,
    DateField,
    Model,
    SqliteDatabase,
)

BASE_DIR = Path(__file__).resolve().parents[2]
db_path = BASE_DIR / "app" / "store" / "roadtax.db"

db = SqliteDatabase(str(db_path))


class BaseModel(Model):
    class Meta:
        database = db


class Vehicle(BaseModel):
    vehicle_id = CharField(primary_key=True)
    vehicle_no = CharField(null=False)
    expiry_date = DateField(null=False)
    is_informed = BooleanField(default=False)
    is_inspected = BooleanField(default=False)
    is_renewed = BooleanField(default=False)


def date_parse(date_input):

    if isinstance(date_input, dt.date):
        return date_input

    if isinstance(date_input, str):
        formats = ["%d-%m-%Y", "%Y-%m-%d"]

        for fmt in formats:
            try:
                return dt.datetime.strptime(date_input, fmt).date()

            except ValueError:
                continue

    raise ValueError("Date cannot be Parsed. Please provide a valid date.")


class Crud:
    def __init__(self):
        db.connect()
        self.update_row = None
        self.parsed_date = None

    # `@classmethod
    # def create_vehicle(cls, vehicle_id, vehicle_no, expiry_date) -> str:
    #     # creates a new vehicle entry in db when called.
    #
    #     db.create_tables([Vehicle], safe=True)
    #     try:
    #         parsed_date = expiry_date
    #
    #     except ValueError:
    #         manual_date_input = input("Enter date manually: ")
    #         parsed_date = date_parse(manual_date_input)
    #
    #     try:
    #         Vehicle.create(
    #             vehicle_id=vehicle_id,
    #             vehicle_no=vehicle_no,
    #             expiry_date=parsed_date
    #         )
    #         return "New record created"
    #
    #     except IntegrityError:
    #         Vehicle.update(expiry_date=parsed_date).where(Vehicle.vehicle_id == vehicle_id).execute()
    #         return "Attempting to make change to existing vehicle."`

    @classmethod
    def create_vehicle(cls, vehicle_no, expiry_date, vehicle_id=None) -> Vehicle | str:
        # creates a new vehicle entry in db when called.

        db.create_tables([Vehicle], safe=True)

        try:
            parsed_date = expiry_date

        except ValueError:
            manual_date_input = input("Enter date manually: ")
            parsed_date = date_parse(manual_date_input)

        # if not vehicle_id:
        #     # print("Attempting updating")
        #     Vehicle.update(expiry_date=parsed_date).where(
        #         Vehicle.vehicle_no == vehicle_no
        #     ).execute()
        #     # print("Done Updating")
        #     return "Attempting to make change to existing vehicle."
        # else:
        #     # print("Attempting new vehicle creation")
        #     new_record = Vehicle.create(
        #         vehicle_id=vehicle_id, vehicle_no=vehicle_no, expiry_date=parsed_date
        #     )

        if not vehicle_id:
            match_count = (
                Vehicle.select().where(Vehicle.vehicle_no == vehicle_no).count()
            )
            if match_count != 0:
                Vehicle.update(expiry_date=parsed_date).where(
                    Vehicle.vehicle_no == vehicle_no
                ).execute()
                # print("Done Updating")
                return "Attempting to make change to existing vehicle."

            else:
                new_record = Vehicle.create(
                    vehicle_id=uuid.uuid4(),
                    vehicle_no=vehicle_no,
                    expiry_date=parsed_date,
                )

                return new_record
        else:
            new_record = Vehicle.create(
                vehicle_id=vehicle_id, vehicle_no=vehicle_no, expiry_date=parsed_date
            )

            return new_record

    @classmethod
    def sort_all(cls):
        # sorts all the entries according to expiry_dates

        return list(
            Vehicle.select(Vehicle.vehicle_id, Vehicle.vehicle_no, Vehicle.expiry_date)
            .order_by(Vehicle.expiry_date)
            .tuples()
        )

    @classmethod
    def sort_within(cls, start_date, end_date):
        query = None

        if not end_date:
            query = (
                Vehicle.select()
                .where(Vehicle.expiry_date >= start_date)
                .order_by(Vehicle.expiry_date)
            ).tuples()
        else:
            query = (
                Vehicle.select()
                .where(
                    (Vehicle.expiry_date >= start_date)
                    & (Vehicle.expiry_date <= end_date)
                )
                .order_by(Vehicle.expiry_date)
            ).tuples()

        return list(query)

    def update_checks(self, vehicle, expiry, inform=False, inspect=False, renew=False):
        if vehicle is None:
            return None

        try:
            self.parsed_date = dt.datetime.strptime(expiry, "%Y-%m-%d")

        finally:
            if self.parsed_date:
                self.update_row = (
                    Vehicle.update(
                        is_informed=inform,
                        is_inspected=inspect,
                        is_renewed=renew,
                        expiry_date=self.parsed_date + dt.timedelta(days=182.5),
                    )
                    .where(Vehicle.vehicle_no == vehicle)
                    .execute()
                )
        db.close()

        if inform and inspect and renew:
            return f"{vehicle} renewed, expiry date updated to 6 months from now."

        # return f"{vehicle} updated"
        return self.update_row

    @classmethod
    def delete(cls, vehicle_id) -> str | None:
        if not vehicle_id:
            return None

        Vehicle.delete().where(Vehicle.vehicle_id == vehicle_id).execute()
        return f"Vehicle with id {vehicle_id} deleted successfully."


# db.connect()
# if len(db.get_tables()) == 0:
#     db.create_tables([Vehicle])
#     print("tables created")
#
# c = Crud
# print(c.sort_all())
