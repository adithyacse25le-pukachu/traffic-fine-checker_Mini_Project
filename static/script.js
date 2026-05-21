function checkFine() {

    let vehicleNo =
    document.getElementById("vehicleNo").value;

    if(vehicleNo === ""){

        alert("Please Enter Vehicle Number");

        return;
    }

    fetch('/check_fine', {

        method: 'POST',

        headers: {
            'Content-Type': 'application/json'
        },

        body: JSON.stringify({

            vehicle_no: vehicleNo

        })

    })

    .then(response => response.json())

    .then(data => {

        if(data.length > 0){

            window.location.href =
            `/fine_details/${vehicleNo}`;

        }

        else{

            alert("❌ No Fine Records Found");

        }

    })

    .catch(error => {

        console.log(error);

        alert("Server Error");

    });

}