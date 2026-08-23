from fastapi import FastAPI, Path, HTTPException, Query
from fastapi.responses import JSONResponse
from model.patient import Patient, PatientUpdate
from utils.data_operations import load_data, save_data

app = FastAPI()

# Helper funtion to load data from JSON file

@app.get("/")
def hello():
    return {"message": "Patient Management System API"}


@app.get("/about")
def about():
    return {
        'message' : 'A Fully functional API to manage your patient records'
    }


@app.get("/view")
def view():
    data = load_data()
    return data


@app.get("/patient/{patient_id}")
def view_patient(patient_id : str = Path(..., description = "Id of the patient in the DB", example="P001")):
    data = load_data()
    if patient_id in data :
        return data[patient_id]
    raise HTTPException(status_code = 404, detail = 'Patient not found')
 

@app.get("/sort")
def sort(
    sort_by : str = Query(..., description = 'Sort on the basis of height, weight or bmi'),
    order : str = Query('asc', description = 'Sort in ascending or descending order, default is ascending.')
    ):

    valid_field = ['height', 'weight', 'bmi']
    if sort_by not in valid_field :
        raise HTTPException(status_code = 400, details = f'Invalid field select from {valid_field}')
    if order not in ['asc', 'desc'] :
        raise HTTPdescription(status_code = 400, details = 'Invalid order select between asc and desc')
    data = load_data()
    sort_order = True if order == 'desc' else False
    sorted_data = sorted(data.values(), key = lambda x: x.get(sort_by, 0), reverse = sort_order)
    return sorted_data


@app.post("/create")
def create_patient(patient: Patient):

    # load the data
    data = load_data()

    # check if the patient already exists
    if patient.id in data:
        raise HTTPException(status_code=400, detail="Patient already exists")
    
    # If new patient, add to the database
    new_data = patient.model_dump(exclude=['id'])
    data[patient.id] = new_data

    # Save new data into db, here we are saving in JSON file
    save_data(data)

    return JSONResponse(status_code=201, content={
        "message": f"Patientm {patient.id} created successfully"
    })


@app.put("/edit/{patient_id}")
def update_patient(paitent_id : str, patient_update : PatientUpdate):

    #load the data
    data = load_data()

    # Check if the patient id exist in database
    if paitent_id not in data:
        raise HTTPException(status_code=404, detail="Patient not found!")

    # Update Patient details
    existing_patient_info = data.get(paitent_id)
    upated_patient_info = patient_update.model_dump(exclude_unset=True)
    for key,val in upated_patient_info.items():
        existing_patient_info[key] = val
    existing_patient_info['id'] = paitent_id
    patient_pydantic_obj = Patient(**existing_patient_info)
    existing_patient_info = patient_pydantic_obj.model_dump(exclude=['id'])
    data[paitent_id] = existing_patient_info

    # Save the updated details 
    save_data(data)  

    # Return that patient updated successfully
    return JSONResponse(
        status_code=200,
        content={
            "message": f"Paitent {paitent_id} updated successfully!"
        }
    )


@app.delete("/delete/{paitent_id}")
def delete_patient(paitent_id:str):

    # Load data
    data = load_data()

    # Check if patient exist 
    if paitent_id not in data:
            raise HTTPException(status_code=404, detail="Patient not found!")

    # Remove patient
    data.pop(paitent_id)

    # Save Updated data
    save_data(data)

    return JSONResponse(
        status_code=200,
        content={
            "message" : f"Removed patient f{paitent_id}"
        }
    )