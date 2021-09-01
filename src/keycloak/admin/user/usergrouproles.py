import json

from keycloak.admin import KeycloakAdminBase


class UserGroupRoles(KeycloakAdminBase):
    _BASE = "/auth/realms/{realm}/api/admin/user-group-roles"
    _paths = {
        'collection': _BASE + '/user/{user_id}',
        'single': _BASE + '/user/{user_id}?group={group_id}',
        'bulk': _BASE + '/group/{group_id}'
    }

    def __init__(self, realm_name, user_id, *args, **kwargs):
        self._realm_name = realm_name
        self._user_id = user_id
        super(UserGroupRoles, self).__init__(*args, **kwargs)

    def all(self):
        """
        Return a list of group policies and scopes with the given user id.
        """
        return self._client.get(
            url=self._client.get_full_url(
                self.get_path(
                    'collection',
                    realm=self._realm_name,
                    user_id=self._user_id
                )
            )
        )

    def by_group_id(self, group_id):
        """
        Return the policies and scopes with the given user id and group id.
        """
        return self._client.get(
            url=self._client.get_full_url(
                self.get_path(
                    'single',
                    realm=self._realm_name,
                    user_id=self._user_id,
                    group_id=group_id
                )
            )
        )

    def grant(self, policy, group_id=None, group_name=None):
        """
        grant policy/role to a user for a given group
        """
        payload = {
            "policy": policy
        }
        if group_id:
            payload["groupId"] = group_id
        elif group_name:
            payload["groupName"] = group_name

        result = self._client.put(
            url=self._client.get_full_url(
                self.get_path(
                    'collection',
                    realm=self._realm_name,
                    user_id=self._user_id
                )
            ),
            data=json.dumps(payload, sort_keys=True)
        )
        return result

    def bulk_fetch_group_member_roles(self, group_id):
        """
        Return the members and their roles of a given group.
        """
        return self._client.get(
            url=self._client.get_full_url(
                self.get_path(
                    'bulk',
                    realm=self._realm_name,
                    group_id=group_id
                )
            )
        )
