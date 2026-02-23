// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * @title SignatureVerificationRegistry
 * @dev Store and verify signature verification records on blockchain
 */

contract SignatureVerificationRegistry {
    
    // Struct for signature verification record
    struct VerificationRecord {
        address verifier;
        string username;
        string dataHash;
        string verificationStatus;
        uint256 confidence;
        uint256 timestamp;
        bool isGemuine;
    }
    
    // Struct for user registration
    struct User {
        address walletAddress;
        string username;
        string email;
        string signatureHash;
        uint256 registrationDate;
        bool isActive;
    }
    
    // Storage
    mapping(string => User) public users;
    mapping(string => VerificationRecord[]) public verificationRecords;
    mapping(string => uint256) public userVerificationCount;
    
    address public owner;
    uint256 public totalRecords;
    bool public paused;
    
    // Events
    event UserRegistered(string indexed username, address indexed userAddress, uint256 timestamp);
    event SignatureVerified(string indexed username, string status, uint256 confidence, uint256 timestamp);
    event VerificationRecorded(string indexed username, uint256 recordIndex, uint256 timestamp);
    event OwnershipTransferred(address indexed previousOwner, address indexed newOwner);
    event ContractPaused(bool isPaused, uint256 timestamp);
    
    // Modifiers
    modifier onlyOwner() {
        require(msg.sender == owner, "Only owner can call this function");
        _;
    }
    
    modifier whenNotPaused() {
        require(!paused, "Contract is paused");
        _;
    }
    
    modifier validUsername(string memory username) {
        require(bytes(username).length > 0 && bytes(username).length <= 255, "Invalid username");
        _;
    }
    
    // Constructor
    constructor() {
        owner = msg.sender;
        totalRecords = 0;
        paused = false;
    }
    
    /**
     * @dev Register a new user with their signature
     */
    function registerUser(
        string memory username,
        string memory email,
        string memory signatureHash
    ) public validUsername(username) whenNotPaused {
        
        require(bytes(users[username].username).length == 0, "Username already exists");
        require(bytes(email).length > 0, "Email cannot be empty");
        require(bytes(signatureHash).length > 0, "Signature hash cannot be empty");
        
        users[username] = User(
            msg.sender,
            username,
            email,
            signatureHash,
            block.timestamp,
            true
        );
        
        emit UserRegistered(username, msg.sender, block.timestamp);
    }
    
    /**
     * @dev Record a signature verification
     */
    function recordVerification(
        string memory username,
        string memory dataHash,
        string memory verificationStatus,
        uint256 confidence,
        bool isGenuine
    ) public validUsername(username) whenNotPaused {
        
        User storage user = users[username];
        require(user.isActive, "User not found or inactive");
        require(bytes(dataHash).length > 0, "Data hash cannot be empty");
        require(bytes(verificationStatus).length > 0, "Status cannot be empty");
        require(confidence <= 100, "Confidence must be between 0 and 100");
        
        VerificationRecord memory record = VerificationRecord(
            msg.sender,
            username,
            dataHash,
            verificationStatus,
            confidence,
            block.timestamp,
            isGenuine
        );
        
        verificationRecords[username].push(record);
        userVerificationCount[username]++;
        totalRecords++;
        
        emit SignatureVerified(username, verificationStatus, confidence, block.timestamp);
        emit VerificationRecorded(username, verificationRecords[username].length - 1, block.timestamp);
    }
    
    /**
     * @dev Get user information
     */
    function getUser(string memory username) public view returns (User memory) {
        require(users[username].isActive, "User not found");
        return users[username];
    }
    
    /**
     * @dev Get verification record count for user
     */
    function getVerificationCount(string memory username) public view returns (uint256) {
        return verificationRecords[username].length;
    }
    
    /**
     * @dev Get specific verification record
     */
    function getVerificationRecord(string memory username, uint256 index) 
        public view returns (VerificationRecord memory) {
        
        require(index < verificationRecords[username].length, "Record index out of bounds");
        return verificationRecords[username][index];
    }
    
    /**
     * @dev Get all verification records for user
     */
    function getAllVerificationRecords(string memory username) 
        public view returns (VerificationRecord[] memory) {
        
        return verificationRecords[username];
    }
    
    /**
     * @dev Deactivate user account
     */
    function deactivateUser(string memory username) public onlyOwner validUsername(username) {
        require(users[username].isActive, "User not found or already inactive");
        users[username].isActive = false;
    }
    
    /**
     * @dev Reactivate user account
     */
    function reactivateUser(string memory username) public onlyOwner validUsername(username) {
        require(!users[username].isActive, "User is already active");
        users[username].isActive = true;
    }
    
    /**
     * @dev Pause/unpause contract
     */
    function togglePause() public onlyOwner {
        paused = !paused;
        emit ContractPaused(paused, block.timestamp);
    }
    
    /**
     * @dev Transfer ownership
     */
    function transferOwnership(address newOwner) public onlyOwner {
        require(newOwner != address(0), "Invalid address");
        address previousOwner = owner;
        owner = newOwner;
        emit OwnershipTransferred(previousOwner, newOwner);
    }
    
    /**
     * @dev Get contract statistics
     */
    function getStatistics() public view returns (
        uint256 totalUsersCount,
        uint256 totalVerificationsCount,
        bool isPaused
    ) {
        return (0, totalRecords, paused); // totalUsers would need separate tracking
    }
}
