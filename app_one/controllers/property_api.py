
import json
import math
from urllib import request
from urllib.parse import parse_qs

from odoo import http


def invalid_response(error, status):
    response_body = {
        'error': error
    }
    return request.make_json_response(response_body, status=status)


def valid_response(data, status, pagination_info=None):
    response_body = {
        'data': data,
        'message': 'successfully'
    }

    if pagination_info:
        response_body['pagination_info'] = pagination_info

    return request.make_json_response(response_body, status=status)


class PropertyApi(http.Controller):

    # =========================
    # CREATE PROPERTY
    # =========================

    # @http.route(
    #     '/v1/property',
    #     methods=['POST'],
    #     type='http',
    #     auth='none',
    #     csrf=False
    # )
    # def post_property(self):
    #     args = http.request.httprequest.data.decode()
    #     vals = json.loads(args)
    #
    #     res = http.request.env['property'].sudo().create(vals)
    #
    #     if res:
    #         return http.request.make_json_response({
    #             'message': 'Property has been created successfully',
    #             'id': res.id,
    #             'name': res.name,
    #         }, status=200)


    # =========================
    # CREATE PROPERTY JSON
    # =========================

    @http.route(
        '/v1/property/json',
        methods=['POST'],
        type='http',
        auth='none',
        csrf=False
    )
    def post_property_json(self):
        args = request.httprequest.data.decode()
        vals = json.loads(args)
        if not vals.get('name'):
            return request.make_json_response({
                'message': 'Name is required!',
            }, status=200)
        try:
            cr = request.env.cr
            columns = ','.join(vals.keys())
            values = ','.join(['%s'] * len(vals))
            query = """INSERT INTO property ({columns}) VALUES ({values}) RETURNING id, name, postcode"""
            cr.excute(query, tuple(vals.values()))
            res = cr.fetchone()
            print(res)
             #res = request.env['property'].sudo().create(vals)

            if res:
               return request.make_json_response({
                 'message': 'Property has been created successfully',
                 'id': res[0],
                 'name': res[1],
               }, status=200)
        except Exception as error:
            return request.make_json_response({
                'message': 'error',
            }, status=400)


    # =========================
    # UPDATE PROPERTY
    # =========================

    @http.route(
        '/v1/property/<int:property_id>',
        methods=['PUT'],
        type='http',
        auth='none',
        csrf=False
    )
    def update_property(self, property_id):
        try:
            property_record = http.request.env['property'].sudo().search(
                [('id', '=', property_id)],
                limit=1
            )

            if not property_record:
                return http.request.make_json_response({
                    'message': 'ID does not exist'
                }, status=400)

            args = http.request.httprequest.data.decode()
            vals = json.loads(args)

            print(vals)

            property_record.write(vals)

            print(property_record.garden_area)

            return http.request.make_json_response({
                'message': 'Property has been updated successfully',
                'id': property_record.id,
                'name': property_record.name,
            }, status=200)

        except Exception as error:
            print(error)

            return http.request.make_json_response({
                'message': 'error'
            }, status=400)


    # =========================
    # GET PROPERTY LIST
    # =========================

    @http.route(
        '/v1/properties',
        methods=['GET'],
        type='http',
        auth='none',
        csrf=False
    )
    def get_property_list(self):
        try:
            params = parse_qs(
                request.httprequest.query_string.decode('utf-8')
            )

            print(params)

            property_domain = []

            page = None
            offset = None
            limit = 5

            if params:

                if params.get('limit'):
                    limit = int(params.get('limit')[0])

                if params.get('page'):
                    page = int(params.get('page')[0])

                if page:
                    offset = (page * limit) - limit

                if params.get('state'):
                    property_domain += [
                        ('state', '=', params.get('state')[0])
                    ]

            property_ids = request.env['property'].sudo().search(
                property_domain,
                offset=offset,
                limit=limit,
                order='id desc'
            )

            property_count = request.env['property'].sudo().search_count(
                property_domain
            )

            print(limit)
            print(page)
            print(property_ids)
            print(property_count)

            if not property_ids:
                return http.request.make_json_response({
                    'message': 'There are no records!'
                }, status=400)

            return valid_response(
                [
                    {
                        'id': property_id.id,
                        'name': property_id.name,
                        'ref': property_id.ref,
                        'description': property_id.description,
                        'bedrooms': property_id.bedrooms,
                    }
                    for property_id in property_ids
                ],
                pagination_info={
                    'page': page if page else 1,
                    'limit': limit,
                    'pages': math.ceil(property_count / limit)
                    if limit else 1,
                    'count': property_count,
                },
                status=200
            )

        except Exception as error:
            print(error)

            return http.request.make_json_response({
                'message': 'error'
            }, status=400)


    # =========================
    # DELETE PROPERTY
    # =========================

    @http.route(
        '/v1/property/<int:property_id>',
        methods=['DELETE'],
        type='http',
        auth='none',
        csrf=False
    )
    def delete_property(self, property_id):
        try:
            property_record = http.request.env['property'].sudo().search(
                [('id', '=', property_id)],
                limit=1
            )

            if not property_record:
                return http.request.make_json_response({
                    'error': 'ID does not exist'
                }, status=400)

            property_record.unlink()

            return http.request.make_json_response({
                'message': 'Property has been deleted successfully',
            }, status=200)

        except Exception as error:
            print(error)

            return http.request.make_json_response({
                'error': 'error'
            }, status=400)


    # =========================
    # GET SINGLE PROPERTY
    # =========================

    @http.route(
        '/v1/property/<int:property_id>',
        methods=['GET'],
        type='http',
        auth='none',
        csrf=False
    )
    def get_property(self, property_id):
        try:
            property_record = http.request.env['property'].sudo().search(
                [('id', '=', property_id)],
                limit=1
            )

            if not property_record:
                return invalid_response(
                    'ID does not exist',
                    status=400
                )

            return valid_response(
                {
                    'id': property_record.id,
                    'name': property_record.name,
                    'ref': property_record.ref,
                    'description': property_record.description,
                    'bedrooms': property_record.bedrooms,
                },
                status=200
            )

        except Exception as error:
            print(error)

            return http.request.make_json_response({
                'message': 'error'
            }, status=400)

