from mysql import connector

class DbConnect:

    def get_connection(self):
          
        try:

            self.connection= connector.connect(
               user = "root",
               password="Mohammed$12$",
               database="gym_db1",
               host="localhost"

             )
             
            return self.connection
        except Exception as e :

            return None
        
class MemberShipCreateListView(DbConnect):

    def get(self):

        try:

            self.connection=super().get_connection()
            self.cursor = self.connection.cursor()

            query = "select * from member"

            self.cursor.execute(query)

            records = self.cursor.fetchall()
            print(records)
            return records

        except Exception as e:

            return []

    def post(self,**kwargs):

        try:
            self.connection=super().get_connection()
            self.cursor =self.connection.cursor()

            query = "insert into member(name,phone,plan,fee,joined_on)values(%s,%s,%s,%s,%s)"
            value = [v for v in kwargs.values()]

            self.cursor.execute(query,value)
            self.connection.commit()

            print("records are inserted.....")

        except Exception as e:
            print(e)

class MembershipRetrieveUpdateDeleteView(DbConnect):

    def get_object(self,id=None):

        try:

            self.connection = super().get_connection()
            self.cursor = self.connection.cursor()

            query ="select * from member where id = %s"

            values =(id,)

            self.cursor.execute(query,values)
            record = self.cursor.fetchone()

            return record
        except Exception as e:
            print(e)

    def retrieve(self,id=None):

        record= self.get_object(id=id)

        if record !=  None :

            print(record)

        else:
            print("no matching record found")

    def delete(self,id=None):

        record = self.get_object(id=id)

        if record != None:

            try:

                self.connection=super().get_connection()
                self.cursor = self.connection.cursor()

                query = "delete from member where id = %s"
                value=(id,)

                self.cursor.execute(query,value)
                self.connection.commit()

                print("record deledted.....")

            except Exception as e:

                print(e)
        else:
            print("no matchig record....")



    def put(self,id=None,**kwargs):

        record = self.get_object(id=id)

        if record != None:
            try:
                self.connection = super().get_connection()
                self.cursor=self.connection.cursor() 

                place_holder=""

                for k in kwargs.keys():

                    place_holder += k +"=%s,"

                place_holder = place_holder.rstrip(",")

                query = f"update member set {place_holder} where id = %s"

                values = [v for v in kwargs.values()]

                values.append(id)

                self.cursor.execute(query,values)

                self.connection.commit()

                print("record has been updated......")

            except Exception as e:
                print(e)

        else:
                print("no matching rocord.....")

        









# from datetime import datetime
# membership_list_creat_insatance = MemberShipCreateListView()


# membership_list_creat_insatance.post(name="ajmal",phone="687554566",plan="1 month",fee="1000",joined_on=datetime.today())

# membership_list_creat_insatance.get()

# m_r_u_d_v_instance= MembershipRetrieveUpdateDeleteView()
# m_r_u_d_v_instance.retrieve(id=2)
# # m_r_u_d_v_instance.delete(id=25)
# m_r_u_d_v_instance.put(id=1,fee=500)
# m_r_u_d_v_instance.retrieve(id=1)