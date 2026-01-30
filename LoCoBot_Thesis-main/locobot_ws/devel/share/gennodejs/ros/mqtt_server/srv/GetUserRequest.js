// Auto-generated. Do not edit!

// (in-package mqtt_server.srv)


"use strict";

const _serializer = _ros_msg_utils.Serialize;
const _arraySerializer = _serializer.Array;
const _deserializer = _ros_msg_utils.Deserialize;
const _arrayDeserializer = _deserializer.Array;
const _finder = _ros_msg_utils.Find;
const _getByteLength = _ros_msg_utils.getByteLength;

//-----------------------------------------------------------


//-----------------------------------------------------------

class GetUserRequestRequest {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
    }
    else {
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type GetUserRequestRequest
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type GetUserRequestRequest
    let len;
    let data = new GetUserRequestRequest(null);
    return data;
  }

  static getMessageSize(object) {
    return 0;
  }

  static datatype() {
    // Returns string type for a service object
    return 'mqtt_server/GetUserRequestRequest';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return 'd41d8cd98f00b204e9800998ecf8427e';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new GetUserRequestRequest(null);
    return resolved;
    }
};

class GetUserRequestResponse {
  constructor(initObj={}) {
    if (initObj === null) {
      // initObj === null is a special case for deserialization where we don't initialize fields
      this.user_request = null;
    }
    else {
      if (initObj.hasOwnProperty('user_request')) {
        this.user_request = initObj.user_request
      }
      else {
        this.user_request = '';
      }
    }
  }

  static serialize(obj, buffer, bufferOffset) {
    // Serializes a message object of type GetUserRequestResponse
    // Serialize message field [user_request]
    bufferOffset = _serializer.string(obj.user_request, buffer, bufferOffset);
    return bufferOffset;
  }

  static deserialize(buffer, bufferOffset=[0]) {
    //deserializes a message object of type GetUserRequestResponse
    let len;
    let data = new GetUserRequestResponse(null);
    // Deserialize message field [user_request]
    data.user_request = _deserializer.string(buffer, bufferOffset);
    return data;
  }

  static getMessageSize(object) {
    let length = 0;
    length += _getByteLength(object.user_request);
    return length + 4;
  }

  static datatype() {
    // Returns string type for a service object
    return 'mqtt_server/GetUserRequestResponse';
  }

  static md5sum() {
    //Returns md5sum for a message object
    return '2b3a30cd407d02dbc70a0e0317939ad3';
  }

  static messageDefinition() {
    // Returns full string definition for message
    return `
    string user_request  # Risposta del servizio con il messaggio 
    
    
    `;
  }

  static Resolve(msg) {
    // deep-construct a valid message object instance of whatever was passed in
    if (typeof msg !== 'object' || msg === null) {
      msg = {};
    }
    const resolved = new GetUserRequestResponse(null);
    if (msg.user_request !== undefined) {
      resolved.user_request = msg.user_request;
    }
    else {
      resolved.user_request = ''
    }

    return resolved;
    }
};

module.exports = {
  Request: GetUserRequestRequest,
  Response: GetUserRequestResponse,
  md5sum() { return '2b3a30cd407d02dbc70a0e0317939ad3'; },
  datatype() { return 'mqtt_server/GetUserRequest'; }
};
