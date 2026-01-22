pragma solidity >= 0.8.11 <= 0.8.11;

contract CounterFeit {
    string public user_details;
    string public product_details;
    string public product_detailsu;
    string public time_details;
    string public caretaker_details;

    function setUserDetails(string memory ud) public {
        user_details = ud;	
    }

    function getUserDetails() public view returns (string memory) {
        return user_details;
    }
     function setCaretakerDetails(string memory ud) public {
        caretaker_details = ud;	
    }

    function getCaretakerDetails() public view returns (string memory) {
        return caretaker_details;
    }

    function setProductDetails(string memory pd) public {
        product_details = pd;	
    }

    function getProductDetails() public view returns (string memory) {
        return product_details;
    }
     function setProductDetailsu(string memory pd) public {
        product_detailsu = pd;	
    }

    function getProductDetailsu() public view returns (string memory) {
        return product_detailsu;
    }
     function settime(string memory pd) public {
        time_details = pd;	
    }

    function gettime() public view returns (string memory) {
        return time_details;
    }

    constructor() public {
        user_details = "empty";
	product_details = "empty";
    time_details="empty";
    product_detailsu="empty";
    caretaker_details="empty";
    

    }
}